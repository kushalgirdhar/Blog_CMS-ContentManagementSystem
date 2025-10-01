// Live Markdown preview with sanitization
const contentEl = document.getElementById('content');
const previewEl = document.getElementById('preview');
if (contentEl && previewEl && window.marked && window.DOMPurify) {
  const update = () => {
    const html = marked.parse(contentEl.value || "");
    previewEl.innerHTML = DOMPurify.sanitize(html, {USE_PROFILES:{html:true}});
  };
  contentEl.addEventListener('input', update);
  update();
}

// Fade-in on scroll (optional small effect)
const faders = document.querySelectorAll('.fade');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver(entries=>{
    entries.forEach(e=>{
      if(e.isIntersecting){ e.target.classList.add('seen'); }
    });
  },{threshold:.1});
  faders.forEach(el=>io.observe(el));
}

// Double-click / double-tap to select a post and reveal actions
(function(){
  const posts = document.querySelectorAll('.post');

  // Desktop dblclick
  posts.forEach(card=>{
    card.addEventListener('dblclick', () => toggleSelect(card));
  });

  // Mobile double-tap emulation
  let lastTap = 0;
  posts.forEach(card=>{
    card.addEventListener('touchstart', (e) => {
      const now = Date.now();
      if (now - lastTap < 300) {
        e.preventDefault();
        toggleSelect(card);
      }
      lastTap = now;
    }, {passive:true});
  });

  // Click outside to clear selection
  document.addEventListener('click', (e)=>{
    if (!e.target.closest('.post')) clearSelection();
  });

  function toggleSelect(card){
    const already = card.classList.contains('selected');
    clearSelection();
    if (!already) card.classList.add('selected');
  }
  function clearSelection(){
    document.querySelectorAll('.post.selected').forEach(el=>el.classList.remove('selected'));
  }
})();
