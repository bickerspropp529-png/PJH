(() => {
  document.querySelectorAll('.youtube-thumb[data-youtube-id]').forEach((button) => {
    button.addEventListener('click', () => {
      const videoId = button.dataset.youtubeId;
      if (!/^[\w-]{11}$/.test(videoId || '')) return;

      const player = document.createElement('iframe');
      player.className = 'youtube-player';
      player.src = `https://www.youtube-nocookie.com/embed/${videoId}?autoplay=1&rel=0`;
      player.title = button.getAttribute('aria-label') || 'YouTube 视频播放器';
      player.loading = 'lazy';
      player.referrerPolicy = 'strict-origin-when-cross-origin';
      player.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      player.allowFullscreen = true;
      button.replaceWith(player);
    });
  });
})();
