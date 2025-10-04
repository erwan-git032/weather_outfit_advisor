function applyTheme(condition, sunrise, sunset) {
  const body = document.body;
  body.className = body.className.replace(/theme-\S+/g, '');
  
  condition = condition.toLowerCase();
  
  const toMinutes = (t) => {
    const [h, m] = t.split(':').map(Number);
    return h * 60 + m;
  };
  
  const now = new Date();
  const current = now.getHours() * 60 + now.getMinutes();
  const isDay = current >= toMinutes(sunrise) && current < toMinutes(sunset);
  
  // Thèmes jour
  if (isDay) {
    if (condition.includes('ensoleillé') || condition.includes('clear') || condition.includes('dégagé')) {
      body.classList.add('theme-sunny-day');
    } else if (condition.includes('nuageux') || condition.includes('cloud')) {
      body.classList.add('theme-cloudy-day');
    } else if (condition.includes('pluie') || condition.includes('rain')) {
      body.classList.add('theme-rainy-day');
    } else if (condition.includes('orage') || condition.includes('thunder')) {
      body.classList.add('theme-thunder-day');
    } else {
      body.classList.add('theme-default-day');
    }
  } 
  // Thèmes nuit
  else {
    if (condition.includes('pluie') || condition.includes('rain')) {
      body.classList.add('theme-rainy-night');
    } else if (condition.includes('nuageux') || condition.includes('cloud')) {
      body.classList.add('theme-cloudy-night');
    } else {
      body.classList.add('theme-night');
    }
  }
}


document.addEventListener('DOMContentLoaded', () => {
  const body = document.body;
  const condition = body.getAttribute('data-condition');
  const sunrise = body.getAttribute('data-sunrise');
  const sunset = body.getAttribute('data-sunset');
  
  if (condition && sunrise && sunset) {
    applyTheme(condition, sunrise, sunset);
  } else {
    body.classList.add('theme-default-day');
  }
});