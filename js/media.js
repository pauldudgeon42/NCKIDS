/*
 * media.js — importing videos, motion backgrounds and lesson slide images
 * into the library folder, and making the little preview pictures.
 */
(function () {
  const VIDEO_EXT = ['mp4', 'm4v', 'mov', 'webm'];
  const IMAGE_EXT = ['jpg', 'jpeg', 'png', 'gif', 'webp'];

  function id() {
    return (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random()).replace(/-/g, '').slice(0, 12);
  }
  function ext(name) { return (name.split('.').pop() || '').toLowerCase(); }
  function baseName(name) { return name.replace(/\.[^.]+$/, '').replace(/[_]+/g, ' ').trim(); }
  function isVideo(f) { return VIDEO_EXT.includes(ext(f.name)) || (f.type || '').startsWith('video/'); }
  function isImage(f) { return IMAGE_EXT.includes(ext(f.name)) || (f.type || '').startsWith('image/'); }
  /** "Slide2" before "Slide10" */
  const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: 'base' });
  function naturalSort(a, b) { return collator.compare(a.name || a, b.name || b); }

  function canvasToBlob(canvas) {
    return new Promise((resolve) => canvas.toBlob(resolve, 'image/jpeg', 0.82));
  }

  /** Load a video file, check Chrome can show it, and grab a frame. */
  function probeVideo(file) {
    // A file already on disk in the Mac app (e.g. a ProContent download) is checked in place, not read into memory.
    return file.ncUrl ? probeUrl(file.ncUrl, false) : probeUrl(URL.createObjectURL(file), true);
  }
  /** Same, for a URL (e.g. a video already saved in the library). */
  function probeUrl(url, revoke) {
    return new Promise((resolve) => {
      const v = document.createElement('video');
      if (!url.startsWith('blob:')) v.crossOrigin = 'anonymous'; // lets us draw a frame from library files
      v.muted = true; v.preload = 'auto'; v.playsInline = true;
      let done = false;
      const finish = (result) => {
        if (done) return; done = true;
        clearTimeout(timer);
        v.removeAttribute('src'); v.load();
        if (revoke) URL.revokeObjectURL(url);
        resolve(result);
      };
      const timer = setTimeout(() => finish({ ok: false, reason: 'took too long to open' }), 20000);
      v.onerror = () => finish({ ok: false, reason: 'this video format can’t play in Chrome' });
      v.onloadedmetadata = () => {
        if (!v.videoWidth) { finish({ ok: false, reason: 'Chrome can’t show the picture in this video format' }); return; }
        v.currentTime = Math.min(1, (v.duration || 2) * 0.1);
      };
      v.onseeked = async () => {
        const c = document.createElement('canvas');
        c.width = 480; c.height = Math.round(480 * (v.videoHeight / v.videoWidth)) || 270;
        try { c.getContext('2d').drawImage(v, 0, 0, c.width, c.height); } catch (e) { /* ignore */ }
        finish({ ok: true, duration: v.duration || 0, thumb: await canvasToBlob(c) });
      };
      v.src = url;
    });
  }

  async function imageThumb(file) {
    try {
      const bmp = await createImageBitmap(file);
      const c = document.createElement('canvas');
      c.width = 480; c.height = Math.round(480 * (bmp.height / bmp.width)) || 270;
      c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
      return await canvasToBlob(c);
    } catch (e) { return null; }
  }

  // ---------- PDFs → slide pictures (PDF.js, in vendor/pdfjs) ----------
  let pdfjs = null;
  async function loadPdfJs() {
    if (pdfjs) return pdfjs;
    try {
      await import(new URL('vendor/pdfjs/polyfills.mjs', location.href).href);
      pdfjs = await import(new URL('vendor/pdfjs/pdf.min.mjs', location.href).href);
      pdfjs.GlobalWorkerOptions.workerSrc = new URL('vendor/pdfjs/worker.mjs', location.href).href;
      return pdfjs;
    } catch (e) {
      throw new Error('PDFs can be turned into slides in the Mac app. (Chrome blocks it when the page is opened from a file.)');
    }
  }
  /** Render every page of a PDF ({ url } or { data: ArrayBuffer }) to a JPEG about 1920 pixels wide. */
  async function pdfPages(source, onPage) {
    const lib = await loadPdfJs();
    const task = lib.getDocument(source.url ? { url: source.url } : { data: source.data });
    const doc = await task.promise;
    const out = [];
    for (let n = 1; n <= doc.numPages; n++) {
      const page = await doc.getPage(n);
      const base = page.getViewport({ scale: 1 });
      const vp = page.getViewport({ scale: Math.min(4, 1920 / base.width) });
      const c = document.createElement('canvas');
      c.width = Math.round(vp.width); c.height = Math.round(vp.height);
      const ctx = c.getContext('2d');
      ctx.fillStyle = '#FFFFFF'; ctx.fillRect(0, 0, c.width, c.height);
      await page.render({ canvasContext: ctx, viewport: vp }).promise;
      out.push(await new Promise((res) => c.toBlob(res, 'image/jpeg', 0.9)));
      page.cleanup();
      if (onPage) onPage(n, doc.numPages);
    }
    try { await (task.destroy ? task.destroy() : doc.destroy()); } catch (e) { /* already closed */ }
    return out;
  }

  // ---------- spotting the same file twice ----------
  /**
   * A file's fingerprint: "size:hash" of its first and last 256 KB. The Mac app works it out
   * on disk (desktop/main.js, fs:fingerprint); the browser version gives the same answer.
   */
  async function fingerprint(path) {
    if (window.NCDesktop && window.NCDesktop.fs && window.NCDesktop.fs.fingerprint) return window.NCDesktop.fs.fingerprint(path);
    const blob = await (await fetch(await Store.url(path))).blob();
    const CH = 262144, size = blob.size;
    const head = new Uint8Array(await blob.slice(0, CH).arrayBuffer());
    const tail = size > CH ? new Uint8Array(await blob.slice(Math.max(CH, size - CH)).arrayBuffer()) : new Uint8Array(0);
    const all = new Uint8Array(head.length + tail.length);
    all.set(head); all.set(tail, head.length);
    const h = new Uint8Array(await crypto.subtle.digest('SHA-256', all));
    return size + ':' + Array.from(h, (b) => b.toString(16).padStart(2, '0')).join('').slice(0, 24);
  }
  /** An item's fingerprint, worked out once and then kept in the library. */
  async function fpOf(item) {
    if (!item.fp && item.path) {
      try { item.fp = await fingerprint(item.path); } catch (e) { item.fp = 'unreadable:' + item.path; }
    }
    return item.fp;
  }
  /** The first item in `list` that is the same file, or null. */
  async function findSame(list, fp, except) {
    for (const x of list) if (x !== except && x.path && (await fpOf(x)) === fp) return x;
    return null;
  }
  /** The lesson (other than `except`) whose slides are exactly the same pictures in the same order. */
  async function findSameLesson(lesson) {
    const mine = [];
    for (const s of lesson.slides) mine.push(await fpOf(s));
    for (const l of Store.data.lessons) {
      if (l === lesson || l.slides.length !== mine.length || !mine.length) continue;
      let same = true;
      for (let i = 0; i < mine.length && same; i++) same = (await fpOf(l.slides[i])) === mine[i];
      if (same) return l;
    }
    return null;
  }

  /** Add a just-built lesson to the library, unless it's the same as one already there. */
  async function keepUnlessSame(lesson) {
    const same = await findSameLesson(lesson);
    if (same) {
      await Store.remove(`media/lessons/${lesson.id}`);
      same.duplicate = true; // read once by the caller
      Store.save();
      return same;
    }
    Store.data.lessons.push(lesson);
    Store.save();
    return lesson;
  }

  async function saveThumb(itemId, blob) {
    if (!blob) return null;
    return Store.writeFile(`media/thumbs/${itemId}.jpg`, blob);
  }

  const Media = {
    id, ext, baseName, isVideo, isImage, naturalSort, VIDEO_EXT, IMAGE_EXT,
    fingerprint, fpOf, findSame, findSameLesson,

    /**
     * Motion (or still) backgrounds. Returns {added:[], problems:[], skipped:[{name, as}]}.
     * A file that's already in Backgrounds is skipped (skipped[].as is the one already there).
     */
    async importBackgrounds(files, onProgress) {
      const added = [], problems = [], skipped = [];
      let n = 0;
      for (const f of files) {
        n++; if (onProgress) onProgress(`Importing ${n} of ${files.length}: ${f.name}`);
        const bid = id();
        const kind = isVideo(f) ? 'video' : isImage(f) ? 'image' : null;
        if (!kind) { problems.push(`${f.name}: not a video or picture`); continue; }
        let p = null;
        if (kind === 'video') {
          p = await probeVideo(f);
          if (!p.ok) { problems.push(`${f.name}: ${p.reason}`); continue; }
        }
        const path = await Store.writeFile(`media/backgrounds/${bid}.${ext(f.name)}`, f);
        const fp = await fingerprint(path);
        const same = await findSame(Store.data.backgrounds.concat(added), fp);
        if (same) { await Store.remove(path); skipped.push({ name: f.name, as: same }); continue; }
        const thumb = await saveThumb(bid, kind === 'video' ? p.thumb : await imageThumb(f));
        added.push({ id: bid, title: baseName(f.name), type: kind, path, thumb, fp, added: Date.now() });
      }
      Store.data.backgrounds.push(...added);
      Store.save();
      return { added, problems, skipped };
    },

    /** Lesson videos (played with sound). */
    async importVideos(files, onProgress) {
      const added = [], problems = [], skipped = [];
      let n = 0;
      for (const f of files) {
        n++; if (onProgress) onProgress(`Importing ${n} of ${files.length}: ${f.name}`);
        if (!isVideo(f)) { problems.push(`${f.name}: not a video file`); continue; }
        const p = await probeVideo(f);
        if (!p.ok) { problems.push(`${f.name}: ${p.reason}. Convert it to MP4 (H.264) and try again.`); continue; }
        const vid = id();
        const path = await Store.writeFile(`media/videos/${vid}.${ext(f.name)}`, f);
        const fp = await fingerprint(path);
        const same = await findSame(Store.data.videos.concat(added), fp);
        if (same) { await Store.remove(path); skipped.push({ name: f.name, as: same }); continue; }
        const thumb = await saveThumb(vid, p.thumb);
        added.push({ id: vid, title: baseName(f.name), path, thumb, fp, duration: p.duration, added: Date.now() });
      }
      Store.data.videos.push(...added);
      Store.save();
      return { added, problems, skipped };
    },

    /**
     * New lesson from slide images (JPEGs exported from PowerPoint, etc).
     * If a lesson with exactly the same pictures already exists, that one is returned
     * (with .duplicate = true) and nothing new is added.
     */
    async importLesson(files, title, onProgress) {
      const lesson = { id: id(), title: title || 'New lesson', slides: [], added: Date.now() };
      await this.addLessonSlides(lesson, files, onProgress);
      return keepUnlessSame(lesson);
    },

    /** Add pictures to a lesson, skipping any it already has. Returns {added, skipped}. */
    async addLessonSlides(lesson, files, onProgress) {
      const images = Array.from(files).filter(isImage).sort(naturalSort);
      let n = 0, added = 0, skipped = 0;
      for (const f of images) {
        n++; if (onProgress) onProgress(`Copying slide ${n} of ${images.length}`);
        const sid = id();
        const path = await Store.writeFile(`media/lessons/${lesson.id}/${sid}.${ext(f.name)}`, f);
        const fp = await fingerprint(path);
        if (await findSame(lesson.slides, fp)) { await Store.remove(path); skipped++; continue; }
        lesson.slides.push({ id: sid, path, name: f.name, fp });
        added++;
      }
      if (!lesson.thumb && lesson.slides.length) lesson.thumb = lesson.slides[0].path;
      Store.save();
      return { added, skipped };
    },

    async importLogo(file) {
      if (!isImage(file)) throw new Error('Please choose a picture file (PNG or JPEG).');
      if (Store.data.settings.logo) await Store.remove(Store.data.settings.logo);
      const path = await Store.writeFile(`media/logo-${id()}.${ext(file.name)}`, file);
      Store.data.settings.logo = path;
      Store.save();
      return path;
    },

    probeUrl,
    pdfPages,
    /** New lesson from a PDF file (each page becomes a slide). */
    async importPdfLesson(file, title, onProgress) {
      const pages = await pdfPages({ data: await file.arrayBuffer() }, (n, total) => onProgress && onProgress(`Turning page ${n} of ${total} into a slide`));
      const lesson = { id: id(), title: title || baseName(file.name), slides: [], added: Date.now() };
      for (let i = 0; i < pages.length; i++) {
        const sid = id();
        lesson.slides.push({ id: sid, path: await Store.writeFile(`media/lessons/${lesson.id}/${sid}.jpg`, pages[i]), name: `Page ${i + 1}` });
      }
      lesson.thumb = lesson.slides[0] && lesson.slides[0].path;
      return keepUnlessSame(lesson);
    },

    /** All files inside a folder the user picks (e.g. a curriculum bundle), recursively. */
    async filesFromFolder(dirHandle, filter) {
      const out = [];
      async function walk(d, prefix) {
        for await (const [name, h] of d.entries()) {
          if (name.startsWith('.')) continue;
          if (h.kind === 'directory') await walk(h, prefix + name + '/');
          else {
            const f = await h.getFile();
            if (!filter || filter(f)) out.push(f);
          }
        }
      }
      await walk(dirHandle, '');
      return out;
    },
  };

  window.Media = Media;
})();
