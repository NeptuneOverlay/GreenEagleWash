const fs = require('fs');
const path = require('path');
const seoArticles = require('./seo_data.cjs');

const outputDir = __dirname;
const templatePath = path.join(__dirname, 'index.html');
let template = fs.readFileSync(templatePath, 'utf8');

// Extract Header/Footer
const headerEnd = template.indexOf('</header>') + 9;
const footerStart = template.indexOf('<footer');

if (headerEnd === 8 || footerStart === -1) {
    console.error("Could not find header/footer boundaries in index.html");
    process.exit(1);
}

let headerHtml = template.substring(0, headerEnd);
headerHtml = headerHtml.replace(/href="#([a-zA-Z0-9_-]+)"/g, 'href="/index.html#$1"');
const footerHtml = template.substring(footerStart);

// --- Image Categorization Logic ---
const categories = ['house', 'driveway', 'deck', 'roof', 'fence', 'miscellaneous'];
const imagePools = {};

categories.forEach(cat => {
    const dir = path.join(outputDir, 'public', 'images', cat);
    if (fs.existsSync(dir)) {
        imagePools[cat] = fs.readdirSync(dir).filter(f => f.match(/\.(jpg|jpeg|png|webp)$/i));
    } else {
        imagePools[cat] = [];
    }
});

function getBestImage(service, city, title) {
    let category = 'miscellaneous';
    const s = service.toLowerCase();
    const t = title.toLowerCase();

    // Determine Category
    if (s.includes('house') || s.includes('soft') || t.includes('house')) category = 'house';
    else if (s.includes('concrete') || s.includes('driveway') || s.includes('sidewalk') || t.includes('driveway')) category = 'driveway';
    else if (s.includes('deck') || t.includes('deck')) category = 'deck';
    else if (s.includes('roof') || s.includes('gutter') || t.includes('gutter')) category = 'roof';
    else if (s.includes('fence')) category = 'fence';
    else if (s.includes('pressure')) category = 'miscellaneous'; // Default pressure washing -> misc (equipment etc) or house? 
    // User said: "House wash -> house folder". "Driveway -> driveway".
    // "Pressure washing" implies generic. I'll check miscellaneous content.
    // Ideally duplicate generic images to 'house' if appropriate.

    // Select Image from Pool
    const pool = imagePools[category];
    if (!pool || pool.length === 0) {
        // Fallback to miscellaneous or any random
        const fallback = imagePools['miscellaneous'];
        if (fallback.length > 0) return '/images/miscellaneous/' + fallback[Math.floor(Math.random() * fallback.length)];
        return '/images/miscellaneous/default.jpg'; // Verify existence?
    }

    // Attempt City Match
    const cityMatch = pool.find(img => img.toLowerCase().includes(city.toLowerCase()));
    if (cityMatch) return `/images/${category}/${cityMatch}`;

    // Random
    return `/images/${category}/${pool[Math.floor(Math.random() * pool.length)]}`;
}

// Generate Pages
seoArticles.forEach(article => {
    let pageContent = '';

    // Hero
    pageContent += `
    <div class="project-hero" style="background: linear-gradient(rgba(26, 26, 26, 0.7), rgba(26, 26, 26, 0.7)), url('/images/hero-bg.jpg'); background-size: cover; background-position: center; padding: 120px 0 80px; text-align: center; color: white;">
        <div class="container">
            <h1 style="font-size: 3rem; margin-bottom: 1rem; font-family: var(--font-display);">${article.title}</h1>
            <p style="font-size: 1.25rem; max-width: 800px; margin: 0 auto; line-height: 1.6;">${article.excerpt}</p>
        </div>
    </div>
    `;

    if (article.layout === 'gallery') {
        // Gallery Logic (Use pools to fill gallery?)
        // I'll grab 2 from House, 2 from Driveway, 2 from Misc
        let galleryImgs = [];
        ['house', 'driveway', 'miscellaneous'].forEach(cat => {
            if (imagePools[cat]) galleryImgs.push(...imagePools[cat].slice(0, 2).map(i => `/images/${cat}/${i}`));
        });

        const galleryGrid = galleryImgs.map(imgSrc => `
            <div class="gallery-item" style="border-radius: 8px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.1);">
                <img src="${imgSrc}" alt="Pressure Washing Project" style="width: 100%; height: 250px; object-fit: cover; transition: transform 0.3s;" onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            </div>
        `).join('');

        pageContent += `
        <section class="section" style="padding: 4rem 0;">
            <div class="container">
                <div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 2rem; margin-bottom: 4rem;">
                    ${galleryGrid}
                </div>
                <div class="content-split" style="max-width: 1000px; margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: start;">
                    <div class="text-col">
                        <h2 class="text-green">Our Mission</h2>
                        <p>At Green Eagle Pressure Washing LLC, our mission is to provide the absolute best pressure washing experience in North Carolina...</p>
                        <h3 style="margin-top: 2rem;">About Green Eagle Pressure Washing LLC</h3>
                        <p>Founded locally in Raleigh...</p>
                    </div>
                    <div class="list-col" style="background: #f8f9fa; padding: 2rem; border-radius: 8px;">
                        <h3>Cities We Service</h3>
                        <ul style="list-style: none; padding: 0; line-height: 2;">
                            <li>✓ Raleigh, NC</li>
                            <li>✓ Garner, NC</li>
                            <li>✓ Clayton, NC</li>
                             <li>✓ Knightdale, NC</li>
                            <li>✓ Cary, NC</li>
                             <li>✓ Apex, NC</li>
                        </ul>
                    </div>
                </div>
                <div style="margin-top: 4rem; text-align: center;">
                     <a href="/index.html#contact" class="btn btn-primary btn-lg">Schedule Your Service</a>
                </div>
            </div>
        </section>
        `;

    } else {
        // Standard Article
        const mainImage = getBestImage(article.service, article.city, article.title);

        pageContent += `
        <section class="section" style="padding: 4rem 0;">
            <div class="container">
                <div class="article-layout" style="max-width: 900px; margin: 0 auto;">
                    
                    <h2 class="text-green">${article.service} Services in ${article.city}, NC</h2>
                    <p>At Green Eagle Pressure Washing, we pride ourselves on delivering the highest quality <strong>${article.service}</strong> services...</p>
                    
                    <div style="margin: 2rem 0;">
                        <img src="${mainImage}" alt="${article.service} in ${article.city}" style="width: 100%; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">
                    </div>

                    <h3>Why Choose Professional ${article.service}?</h3>
                    <p>${article.content_focus} Over time, exterior surfaces...</p>
                    <p>We use state-of-the-art equipment...</p>

                    <div class="benefits-box" style="background-color: #f9f9f9; padding: 2rem; border-left: 5px solid var(--color-primary); margin: 2rem 0; border-radius: 4px;">
                        <h4 style="margin-bottom: 1rem;">Our Service Guarantee:</h4>
                        <ul style="list-style-type: none; padding: 0;">
                            <li>✓ <strong>Satisfaction Guaranteed:</strong> We stand behind our work.</li>
                             <li>✓ <strong>Licensed & Insured:</strong> Full protection.</li>
                        </ul>
                    </div>

                    <h3>Contact Green Eagle Today</h3>
                    <p>Schedule your <strong>${article.title}</strong> service with us today.</p>

                    <div style="margin-top: 3rem; text-align: center;">
                        <a href="/index.html#contact" class="btn btn-primary btn-lg">Get a Free Quote</a>
                        <p style="margin-top: 1rem; font-size: 0.9rem;">Or call <a href="tel:9199519225" style="color: var(--color-primary); font-weight: bold;">(919) 951-9225</a></p>
                    </div>

                </div>
            </div>
        </section>
        `;
    }

    let fullHtml = headerHtml + pageContent + footerHtml;
    fullHtml = fullHtml.replace(/<title>.*<\/title>/, `<title>${article.title} | Green Eagle Pressure Washing</title>`);
    fullHtml = fullHtml.replace(/<meta name="description" content=".*">/, `<meta name="description" content="${article.excerpt}">`);

    const filename = `${article.slug}.html`;
    fs.writeFileSync(path.join(outputDir, filename), fullHtml);
    console.log(`Generated: ${filename}`);
});
