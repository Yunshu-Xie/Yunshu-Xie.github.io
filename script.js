// ===== 深浅色切换：记住用户的选择 =====
const root = document.documentElement;
const systemDark = window.matchMedia('(prefers-color-scheme: dark)');

function currentTheme() {
  return root.dataset.theme || (systemDark.matches ? 'dark' : 'light');
}

document.getElementById('themeToggle').addEventListener('click', () => {
  const next = currentTheme() === 'dark' ? 'light' : 'dark';
  root.dataset.theme = next;
  try { localStorage.setItem('theme', next); } catch (e) {}
});

// ===== 页脚年份 =====
document.getElementById('year').textContent = new Date().getFullYear();

// ===== 3D 皮肤预览（skinview3d，靠近视口时才加载）=====
const skinFig = document.querySelector('.skin-viewer');
if (skinFig) {
  const canvas = skinFig.querySelector('canvas');
  const stage = skinFig.querySelector('.skin-stage');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const start = () => {
    const s = document.createElement('script');
    s.src = skinFig.dataset.lib;
    s.onerror = () => { skinFig.hidden = true; };
    s.onload = () => {
      try {
        const viewer = new skinview3d.SkinViewer({
          canvas,
          width: stage.clientWidth,
          height: stage.clientHeight,
          skin: skinFig.dataset.skin,
          model: skinFig.dataset.model || 'auto-detect',
        });
        viewer.zoom = 0.85;
        viewer.playerObject.rotation.y = -0.45;      // 默认 3/4 侧面
        viewer.controls.enableZoom = false;          // 滚轮留给页面滚动
        viewer.controls.enablePan = false;
        canvas.style.touchAction = 'pan-y';          // 手机上竖向滑动仍然滚动页面，横向拖动才旋转
        viewer.animation = new skinview3d.WalkingAnimation();
        viewer.animation.speed = 0.7;
        if (reduceMotion) viewer.animation.paused = true;

        new ResizeObserver(() => viewer.setSize(stage.clientWidth, stage.clientHeight)).observe(stage);
        // 滚出视口时暂停渲染
        new IntersectionObserver(([e]) => { viewer.renderPaused = !e.isIntersecting; }).observe(stage);
      } catch (err) {
        skinFig.hidden = true;                       // 没有 WebGL 等情况：直接不显示
      }
    };
    document.body.appendChild(s);
  };

  const io = new IntersectionObserver((entries) => {
    if (entries.some((e) => e.isIntersecting)) { io.disconnect(); start(); }
  }, { rootMargin: '300px' });
  io.observe(skinFig);
}
