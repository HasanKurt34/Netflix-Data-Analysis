// ============================================
// Netflix Veri Analizi - Main Application
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    const analysis = analyzeData(NETFLIX_DATA);
    
    setTimeout(() => {
        document.getElementById('loading-screen').classList.add('fade-out');
        document.getElementById('app').classList.remove('hidden');
        setTimeout(() => renderDashboard(analysis), 300);
    }, 2000);
    
    observeCharts();
});

// ============================================
// Data Analysis
// ============================================
function analyzeData(data) {
    const movies = data.filter(d => d.type === 'Movie');
    const shows = data.filter(d => d.type === 'TV Show');

    // Yearly counts
    const yearlyAll = {}, yearlyMovies = {}, yearlyShows = {};
    data.forEach(d => {
        const y = extractYear(d.date_added);
        if (!y) return;
        yearlyAll[y] = (yearlyAll[y] || 0) + 1;
        if (d.type === 'Movie') yearlyMovies[y] = (yearlyMovies[y] || 0) + 1;
        else yearlyShows[y] = (yearlyShows[y] || 0) + 1;
    });

    // Genre counts
    const genres = {};
    data.forEach(d => {
        d.listed_in.split(',').map(g => g.trim()).forEach(g => {
            if (g) genres[g] = (genres[g] || 0) + 1;
        });
    });

    // Country counts
    const countries = {};
    data.forEach(d => {
        if (d.country) {
            d.country.split(',').map(c => c.trim()).forEach(c => {
                if (c) countries[c] = (countries[c] || 0) + 1;
            });
        }
    });

    // Rating counts
    const ratings = {};
    data.forEach(d => { if (d.rating) ratings[d.rating] = (ratings[d.rating] || 0) + 1; });

    // Peak year
    const peakYear = Object.entries(yearlyAll).sort((a, b) => b[1] - a[1])[0];

    // Sorted genres & countries
    const topGenres = Object.entries(genres).sort((a, b) => b[1] - a[1]).slice(0, 10);
    const topCountries = Object.entries(countries).sort((a, b) => b[1] - a[1]).slice(0, 10);
    const topRatings = Object.entries(ratings).sort((a, b) => b[1] - a[1]).slice(0, 8);

    // Growth analysis
    const sortedYears = Object.keys(yearlyAll).map(Number).sort();
    const growthYears = [];
    for (let i = 1; i < sortedYears.length; i++) {
        const prev = yearlyAll[sortedYears[i - 1]];
        const curr = yearlyAll[sortedYears[i]];
        const growth = ((curr - prev) / prev * 100).toFixed(1);
        if (growth > 0) growthYears.push({ year: sortedYears[i], growth: parseFloat(growth), count: curr });
    }
    const biggestGrowth = growthYears.sort((a, b) => b.growth - a.growth)[0];

    return {
        total: data.length,
        movieCount: movies.length,
        showCount: shows.length,
        moviePercent: (movies.length / data.length * 100).toFixed(1),
        showPercent: (shows.length / data.length * 100).toFixed(1),
        ratio: (movies.length / shows.length).toFixed(2),
        peakYear: peakYear ? peakYear[0] : '-',
        peakYearCount: peakYear ? peakYear[1] : 0,
        yearlyAll, yearlyMovies, yearlyShows,
        topGenres, topCountries, topRatings,
        uniqueCountries: Object.keys(countries).length,
        uniqueGenres: Object.keys(genres).length,
        biggestGrowth, growthYears: growthYears.sort((a, b) => a.year - b.year)
    };
}

function extractYear(dateStr) {
    if (!dateStr) return null;
    // Handle "Month Day, Year" format (e.g. "September 25, 2019")
    const match = dateStr.match(/(\d{4})/);
    if (match) return parseInt(match[1]);
    return null;
}

// ============================================
// Render Dashboard
// ============================================
function renderDashboard(a) {
    // Animate numbers
    animateNumber('total-count', a.total);
    animateNumber('country-count', a.uniqueCountries);
    animateNumber('genre-count', a.uniqueGenres);
    animateNumber('movie-count', a.movieCount);
    animateNumber('show-count', a.showCount);

    document.getElementById('peak-year').textContent = a.peakYear;
    document.getElementById('doughnut-percent').textContent = a.moviePercent + '%';

    // KPI bars
    setTimeout(() => {
        document.getElementById('movie-bar').style.width = a.moviePercent + '%';
        document.getElementById('show-bar').style.width = a.showPercent + '%';

        document.getElementById('peak-bar').style.width = '85%';
    }, 500);

    // Charts
    createTypeChart(a);
    createYearlyChart(a);
    createGenreChart(a);
    createCountryChart(a);
    createRatingChart(a);
    createYearlyTypeChart(a);
    renderInsights(a);
}

function animateNumber(id, target) {
    const el = document.getElementById(id);
    let current = 0;
    const step = Math.ceil(target / 60);
    const timer = setInterval(() => {
        current += step;
        if (current >= target) { current = target; clearInterval(timer); }
        el.textContent = current.toLocaleString('tr-TR');
    }, 20);
}

// ============================================
// Chart Defaults
// ============================================
Chart.defaults.color = '#999';
Chart.defaults.font.family = "'Inter', sans-serif";
Chart.defaults.plugins.legend.labels.padding = 16;
Chart.defaults.plugins.legend.labels.usePointStyle = true;
Chart.defaults.plugins.tooltip.backgroundColor = 'rgba(20,20,20,0.95)';
Chart.defaults.plugins.tooltip.titleFont = { size: 13, weight: '600' };
Chart.defaults.plugins.tooltip.bodyFont = { size: 12 };
Chart.defaults.plugins.tooltip.padding = 12;
Chart.defaults.plugins.tooltip.cornerRadius = 8;
Chart.defaults.plugins.tooltip.borderColor = 'rgba(229,9,20,0.3)';
Chart.defaults.plugins.tooltip.borderWidth = 1;

const COLORS = ['#E50914','#4fc3f7','#66bb6a','#ffa726','#ab47bc','#ec407a','#26a69a','#ef5350','#5c6bc0','#8d6e63'];

// ============================================
// Charts
// ============================================
function createTypeChart(a) {
    new Chart(document.getElementById('typeChart'), {
        type: 'doughnut',
        data: {
            labels: ['Film', 'Dizi'],
            datasets: [{
                data: [a.movieCount, a.showCount],
                backgroundColor: ['#E50914', '#4fc3f7'],
                borderColor: '#1f1f1f',
                borderWidth: 4,
                hoverBorderColor: '#1f1f1f',
                hoverOffset: 8
            }]
        },
        options: {
            responsive: true, maintainAspectRatio: false, cutout: '68%',
            plugins: {
                legend: { position: 'bottom', labels: { font: { size: 13, weight: '500' }, padding: 20 } }
            }
        }
    });
}

function createYearlyChart(a) {
    const years = Object.keys(a.yearlyAll).sort();
    new Chart(document.getElementById('yearlyChart'), {
        type: 'bar',
        data: {
            labels: years,
            datasets: [{
                label: 'İçerik Sayısı',
                data: years.map(y => a.yearlyAll[y]),
                backgroundColor: years.map((_, i) => `rgba(229,9,20,${0.4 + i / years.length * 0.6})`),
                borderColor: '#E50914',
                borderWidth: 1,
                borderRadius: 6,
                borderSkipped: false
            }]
        },
        options: {
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false }, ticks: { font: { size: 11 } } },
                y: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { font: { size: 11 } } }
            }
        }
    });
}

function createGenreChart(a) {
    new Chart(document.getElementById('genreChart'), {
        type: 'bar',
        data: {
            labels: a.topGenres.map(g => g[0].length > 22 ? g[0].substring(0, 20) + '…' : g[0]),
            datasets: [{
                label: 'İçerik',
                data: a.topGenres.map(g => g[1]),
                backgroundColor: COLORS,
                borderRadius: 6,
                borderSkipped: false
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { font: { size: 11 } } },
                y: { grid: { display: false }, ticks: { font: { size: 11 } } }
            }
        }
    });
}

function createCountryChart(a) {
    new Chart(document.getElementById('countryChart'), {
        type: 'bar',
        data: {
            labels: a.topCountries.map(c => c[0].length > 18 ? c[0].substring(0, 16) + '…' : c[0]),
            datasets: [{
                label: 'İçerik',
                data: a.topCountries.map(c => c[1]),
                backgroundColor: COLORS.map(c => c + 'cc'),
                borderRadius: 6,
                borderSkipped: false
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { font: { size: 11 } } },
                y: { grid: { display: false }, ticks: { font: { size: 11 } } }
            }
        }
    });
}

function createRatingChart(a) {
    new Chart(document.getElementById('ratingChart'), {
        type: 'polarArea',
        data: {
            labels: a.topRatings.map(r => r[0]),
            datasets: [{
                data: a.topRatings.map(r => r[1]),
                backgroundColor: COLORS.slice(0, a.topRatings.length).map(c => c + '99'),
                borderColor: COLORS.slice(0, a.topRatings.length),
                borderWidth: 2
            }]
        },
        options: {
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { position: 'right', labels: { font: { size: 11 }, padding: 12 } } },
            scales: { r: { grid: { color: 'rgba(255,255,255,0.06)' }, ticks: { display: false } } }
        }
    });
}

function createYearlyTypeChart(a) {
    const years = [...new Set([...Object.keys(a.yearlyMovies), ...Object.keys(a.yearlyShows)])].sort();
    new Chart(document.getElementById('yearlyTypeChart'), {
        type: 'line',
        data: {
            labels: years,
            datasets: [
                {
                    label: 'Film', data: years.map(y => a.yearlyMovies[y] || 0),
                    borderColor: '#E50914', backgroundColor: 'rgba(229,9,20,0.1)',
                    fill: true, tension: 0.4, pointRadius: 4, pointHoverRadius: 7,
                    pointBackgroundColor: '#E50914', borderWidth: 3
                },
                {
                    label: 'Dizi', data: years.map(y => a.yearlyShows[y] || 0),
                    borderColor: '#4fc3f7', backgroundColor: 'rgba(79,195,247,0.1)',
                    fill: true, tension: 0.4, pointRadius: 4, pointHoverRadius: 7,
                    pointBackgroundColor: '#4fc3f7', borderWidth: 3
                }
            ]
        },
        options: {
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { position: 'top', labels: { font: { size: 13, weight: '500' }, padding: 20 } } },
            scales: {
                x: { grid: { display: false }, ticks: { font: { size: 11 } } },
                y: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { font: { size: 11 } } }
            },
            interaction: { mode: 'index', intersect: false }
        }
    });
}

// ============================================
// Insights
// ============================================
function renderInsights(a) {
    const grid = document.getElementById('insights-grid');
    const insights = [
        { icon: '🎬', title: 'En Çok İçerik Türü', text: `Netflix'te <span class="insight-highlight">Film</span> içerikleri %${a.moviePercent} ile en büyük payı oluşturuyor. Toplam ${a.movieCount.toLocaleString('tr-TR')} film mevcut.`, color: 'red' },
        { icon: '📈', title: 'En Büyük Artış', text: a.biggestGrowth ? `<span class="insight-highlight">${a.biggestGrowth.year}</span> yılında bir önceki yıla göre %${a.biggestGrowth.growth} artış ile en büyük büyüme yaşandı.` : 'Veri yetersiz.', color: 'green' },

        { icon: '🏆', title: 'En Yoğun Yıl', text: `<span class="insight-highlight">${a.peakYear}</span> yılı ${a.peakYearCount.toLocaleString('tr-TR')} içerik ile Netflix'in en verimli yılı oldu.`, color: 'orange' },
        { icon: '🌍', title: 'Global Dağılım', text: `Netflix toplamda <span class="insight-highlight">${a.uniqueCountries}</span> farklı ülkeden içerik sunuyor. ABD ve Hindistan başı çekiyor.`, color: 'blue' },
        { icon: '🎭', title: 'Tür Çeşitliliği', text: `<span class="insight-highlight">${a.uniqueGenres}</span> farklı türde içerik mevcut. "${a.topGenres[0][0]}" en popüler kategori.`, color: 'pink' }
    ];
    grid.innerHTML = insights.map(i => `
        <div class="insight-card ${i.color}">
            <div class="insight-icon">${i.icon}</div>
            <div class="insight-title">${i.title}</div>
            <div class="insight-text">${i.text}</div>
        </div>
    `).join('');
}

// ============================================
// Intersection Observer for Charts
// ============================================
function observeCharts() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });
    
    setTimeout(() => {
        document.querySelectorAll('.chart-card').forEach(card => observer.observe(card));
    }, 500);
}
