const WA_NUMBER = '51964966904';
const YT_LINK_CLASSES =
  'shrink-0 px-4 py-2.5 rounded-full bg-rose-600/20 hover:bg-rose-600/40 border border-rose-500/40 text-rose-200 text-xs font-bold text-center transition-colors';
const WA_LINK_CLASSES =
  'shrink-0 px-4 py-2.5 rounded-full bg-emerald-600/20 hover:bg-emerald-600/35 border border-emerald-500/40 text-emerald-200 text-xs font-bold text-center transition-colors';

function stopAndClearVideoPlayer(playerWrap) {
  if (!playerWrap) return;
  const activeVideo = playerWrap.querySelector('video');
  if (activeVideo) {
    try {
      activeVideo.pause();
    } catch {
      // Ignore pause errors during teardown
    }
    activeVideo.querySelectorAll('source').forEach((src) => src.remove());
    activeVideo.removeAttribute('src');
    activeVideo.load();
  }
  playerWrap.innerHTML = '';
}

export function initDialogs() {
  const videoDialog = document.getElementById('video-modal');
  const qrDialog = document.getElementById('qr-modal');
  const diplomaDialog = document.getElementById('diploma-modal');
  const photoDialog = document.getElementById('photo-modal');

  const playerWrap = document.getElementById('video-modal-player');
  const titleEl = document.getElementById('video-modal-title');
  const metaEl = document.getElementById('video-modal-meta');
  const descEl = document.getElementById('video-modal-desc');
  const ytLinkEl = document.getElementById('video-modal-yt-link');

  const photoTitleEl = document.getElementById('photo-modal-title');
  const photoSubtitleEl = document.getElementById('photo-modal-subtitle');
  const photoMediaEl = document.getElementById('photo-modal-media');
  const photoCaptionEl = document.getElementById('photo-modal-caption');
  const photoOrigLinkEl = document.getElementById('photo-modal-orig-link');

  // Fallback de light dismiss para navegadores sin HTMLDialogElement.prototype.closedBy (ej. Safari)
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    const isOutside = (e, dialog) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    document.querySelectorAll('dialog[closedby="any"]').forEach((dialog) => {
      let pressedOutside = false;
      dialog.addEventListener('pointerdown', (e) => {
        pressedOutside = isOutside(e, dialog);
      });
      dialog.addEventListener('pointerup', (e) => {
        if (pressedOutside && isOutside(e, dialog)) {
          dialog.close();
        }
      });
    });
  }

  // Limpiar returnValue en todo diálogo nativo al cerrar
  document.querySelectorAll('dialog').forEach((dialog) => {
    dialog.addEventListener('close', () => {
      dialog.returnValue = '';
    });
  });

  if (videoDialog) {
    videoDialog.addEventListener('close', () => {
      stopAndClearVideoPlayer(playerWrap);
    });
  }

  if (photoDialog) {
    photoDialog.addEventListener('close', () => {
      if (photoMediaEl) {
        photoMediaEl.innerHTML = '';
      }
    });
  }

  function openVideoModal(video) {
    if (!videoDialog || !video || !video.id) return;
    if (titleEl) titleEl.textContent = video.title;
    if (descEl) descEl.textContent = video.description || '';

    stopAndClearVideoPlayer(playerWrap);
    let localVideoEl = null;

    if (video.source === 'local' && video.videoSrc) {
      if (metaEl) {
        metaEl.textContent = `${video.performer} • ${video.location || 'Huancayo'} • ${video.duration} • Grabación reciente`;
      }
      if (ytLinkEl) {
        const waText = encodeURIComponent(`Hola Show Rumba Latina, vi el video "${video.title}" y deseo cotizar un show similar.`);
        ytLinkEl.href = `https://wa.me/${WA_NUMBER}?text=${waText}`;
        ytLinkEl.textContent = 'Cotizar Show Similar';
        ytLinkEl.className = WA_LINK_CLASSES;
      }
      if (playerWrap) {
        const videoEl = document.createElement('video');
        videoEl.controls = true;
        videoEl.autoplay = true;
        videoEl.playsInline = true;
        videoEl.preload = 'metadata';
        videoEl.width = 848;
        videoEl.height = 480;
        videoEl.className = 'w-full h-full object-contain bg-black';
        if (video.thumbnail) {
          videoEl.poster = video.thumbnail;
        }
        const sourceEl = document.createElement('source');
        sourceEl.src = video.videoSrc;
        sourceEl.type = 'video/mp4';
        videoEl.appendChild(sourceEl);
        playerWrap.appendChild(videoEl);
        localVideoEl = videoEl;
      }
    } else {
      if (metaEl) {
        metaEl.textContent = `${video.performer} • ${video.year} • ${video.duration} • ${video.views} vistas`;
      }
      if (ytLinkEl) {
        ytLinkEl.href = `https://www.youtube.com/watch?v=${encodeURIComponent(video.id)}`;
        ytLinkEl.textContent = 'Abrir en YouTube';
        ytLinkEl.className = YT_LINK_CLASSES;
      }
      if (playerWrap) {
        const iframe = document.createElement('iframe');
        iframe.className = 'w-full h-full';
        iframe.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(video.id)}?autoplay=1&rel=0&modestbranding=1`;
        iframe.title = video.title;
        iframe.setAttribute('frameborder', '0');
        iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
        iframe.setAttribute(
          'allow',
          'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share'
        );
        iframe.allowFullscreen = true;
        playerWrap.appendChild(iframe);
      }
    }

    videoDialog.showModal();
    if (localVideoEl) {
      const playPromise = localVideoEl.play();
      if (playPromise && typeof playPromise.catch === 'function') {
        playPromise.catch(() => {});
      }
    }
  }

  function openPhotoModal(trigger) {
    if (!photoDialog || !trigger) return;
    const base = trigger.getAttribute('data-photo-src');
    if (!base) return;

    const title = trigger.getAttribute('data-photo-title') || 'Show Rumba Latina';
    const subtitle = trigger.getAttribute('data-photo-subtitle') || 'Fotografía oficial en vivo';
    const caption = trigger.getAttribute('data-photo-caption') || '';
    const w = trigger.getAttribute('data-photo-w') || '1200';
    const h = trigger.getAttribute('data-photo-h') || '900';

    if (photoTitleEl) photoTitleEl.textContent = title;
    if (photoSubtitleEl) photoSubtitleEl.textContent = subtitle;
    if (photoCaptionEl) photoCaptionEl.textContent = caption;
    if (photoOrigLinkEl) photoOrigLinkEl.href = `./images/${base}.jpg`;

    if (photoMediaEl) {
      photoMediaEl.innerHTML = '';
      const picture = document.createElement('picture');

      const srcAvif = document.createElement('source');
      srcAvif.srcset = `./images/${base}.avif`;
      srcAvif.type = 'image/avif';

      const srcWebp = document.createElement('source');
      srcWebp.srcset = `./images/${base}.webp`;
      srcWebp.type = 'image/webp';

      const img = document.createElement('img');
      img.src = `./images/${base}.jpg`;
      img.alt = caption || title;
      img.width = Number(w);
      img.height = Number(h);
      img.className = 'max-h-[70dvh] w-auto max-w-full h-auto rounded-xl shadow-2xl';

      picture.append(srcAvif, srcWebp, img);
      photoMediaEl.appendChild(picture);
    }

    photoDialog.showModal();
  }

  document.querySelectorAll('[data-open-qr]').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (qrDialog) {
        qrDialog.showModal();
      }
    });
  });

  document.querySelectorAll('[data-open-diploma]').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (diplomaDialog) {
        diplomaDialog.showModal();
      }
    });
  });

  document.addEventListener('click', (e) => {
    const trigger = e.target.closest?.('[data-open-photo]');
    if (!trigger) return;
    openPhotoModal(trigger);
  });

  return { openVideoModal };
}
