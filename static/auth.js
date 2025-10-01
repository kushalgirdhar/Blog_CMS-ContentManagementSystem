const container = document.querySelector('.container');
const loginTab = document.getElementById('loginTab');
const signupTab = document.getElementById('signupTab');

function setView(view){
  container.setAttribute('data-view', view);
  if(view === 'login'){
    loginTab.classList.add('active');
    signupTab.classList.remove('active');
  }else{
    signupTab.classList.add('active');
    loginTab.classList.remove('active');
  }
}
loginTab.addEventListener('click', () => setView('login'));
signupTab.addEventListener('click', () => setView('signup'));
const params = new URLSearchParams(location.search);
setView(params.get('view') === 'signup' ? 'signup' : 'login');
