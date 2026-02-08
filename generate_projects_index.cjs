const fs = require('fs');
const path = require('path');
const seoArticles = require('./seo_data.cjs');

// --- Configuration ---
const outputDir = __dirname;
const templatePath = path.join(__dirname, 'index.html');
let template = fs.readFileSync(templatePath, 'utf8');
const ITEMS_PER_PAGE = 12;

// --- Image Loading (Unchanged) ---
const categories = ['house', 'driveway', 'deck', 'roof', 'fence', 'miscellaneous'];
let imagePool = [];
categories.forEach(cat => {
    const dir = path.join(outputDir, 'public', 'images', cat);
    if (fs.existsSync(dir)) {
        const files = fs.readdirSync(dir).filter(f => f.match(/\.(jpg|jpeg|png|webp)$/i));
        files.forEach(f => {
            imagePool.push(`/images/${cat}/${f}`);
        });
    }
});
if (imagePool.length === 0) imagePool.push('/images/hero-bg.jpg');

// --- Extract Header/Footer ---
const headerEnd = template.indexOf('</header>') + 9;
const footerStart = template.indexOf('<footer');
if (headerEnd === 8 || footerStart === -1) {
    console.error("Could not find header/footer boundaries");
    process.exit(1);
}
let headerHtml = template.substring(0, headerEnd);
headerHtml = headerHtml.replace(/href="#([a-zA-Z0-9_-]+)"/g, 'href="/index.html#$1"');
const footerHtml = template.substring(footerStart);

// --- Pagination Logic ---
const totalPages = Math.ceil(seoArticles.length / ITEMS_PER_PAGE);

for (let i = 1; i <= totalPages; i++) {
    const pageNum = i;
    const filename = pageNum === 1 ? 'projects.html' : `projects-${pageNum}.html`;

    // Slice Data
    const start = (pageNum - 1) * ITEMS_PER_PAGE;
    const end = start + ITEMS_PER_PAGE;
    const pageItems = seoArticles.slice(start, end);

    // Build Content
    let projectsHtml = `
    <div class="project-hero" style="background: linear-gradient(rgba(26, 26, 26, 0.7), rgba(26, 26, 26, 0.7)), url('/images/hero-bg.jpg'); background-size: cover; background-position: center; padding: 120px 0 80px; text-align: center; color: white;">
        <div class="container">
            <h1 style="font-size: 3rem; margin-bottom: 1rem; font-family: var(--font-display);">${pageNum === 1 ? 'Our Projects & Articles' : `Projects - Page ${pageNum}`}</h1>
            <p style="font-size: 1.25rem; max-width: 800px; margin: 0 auto; line-height: 1.6;">Explore our latest work and helpful guides on pressure washing in the Triangle area.</p>
        </div>
    </div>

    <section class="section" style="padding: 4rem 0;">
        <div class="container">
            <div class="projects-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr)); gap: 2rem;">
    `;

    pageItems.forEach((article, index) => {
        // Use Global Index to pick image so it stays stable across pages? 
        // Or local index. Global is better for image consistency if I re-run.
        const globalIndex = start + index;
        let imgSrc = imagePool[globalIndex % imagePool.length];

        const snippet = article.excerpt.length > 100 ? article.excerpt.substring(0, 100) + '...' : article.excerpt;

        projectsHtml += `
        <article class="project-card" style="background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.08); transition: transform 0.3s;">
            <div class="project-img" style="height: 200px; overflow: hidden;">
                <img src="${imgSrc}" alt="${article.title}" style="width: 100%; height: 100%; object-fit: cover; transition: transform 0.3s;">
            </div>
            <div class="project-content" style="padding: 1.5rem;">
                <div class="meta" style="font-size: 0.85rem; color: #666; margin-bottom: 0.5rem; text-transform: uppercase; letter-spacing: 1px;">${article.service} • ${article.city}</div>
                <h3 style="font-size: 1.25rem; margin-bottom: 0.8rem;"><a href="/${article.slug}.html" style="color: #333; text-decoration: none;">${article.title}</a></h3>
                <p style="color: #555; font-size: 0.95rem; line-height: 1.5; margin-bottom: 1.5rem;">${snippet}</p>
                <a href="/${article.slug}.html" style="color: var(--color-primary); font-weight: bold; font-size: 0.9rem; text-decoration: none;">Read More →</a>
            </div>
        </article>
        `;
    });

    projectsHtml += `
            </div>
            
            <!-- Pagination Controls -->
            <div class="pagination" style="margin-top: 4rem; display: flex; justify-content: center; gap: 0.5rem; align-items: center;">
    `;

    // Prev Button
    if (pageNum > 1) {
        const prevLink = pageNum === 2 ? 'projects.html' : `projects-${pageNum - 1}.html`;
        projectsHtml += `<a href="/${prevLink}" class="btn btn-outline" style="padding: 0.5rem 1rem;">&larr; Prev</a>`;
    }

    // Number Links (Simple: 1, 2, 3...)
    for (let p = 1; p <= totalPages; p++) {
        const link = p === 1 ? 'projects.html' : `projects-${p}.html`;
        const activeStyle = p === pageNum ? 'background: var(--color-primary); color: white; border-color: var(--color-primary);' : '';
        projectsHtml += `<a href="/${link}" class="btn btn-outline" style="padding: 0.5rem 1rem; ${activeStyle}">${p}</a>`;
    }

    // Next Button
    if (pageNum < totalPages) {
        const nextLink = `projects-${pageNum + 1}.html`;
        projectsHtml += `<a href="/${nextLink}" class="btn btn-outline" style="padding: 0.5rem 1rem;">Next &rarr;</a>`;
    }

    projectsHtml += `
            </div>
        </div>
    </section>
    `;

    let fullHtml = headerHtml + projectsHtml + footerHtml;
    // Update Title logic? "Page X"
    fullHtml = fullHtml.replace(/<title>.*<\/title>/, `<title>Projects${pageNum > 1 ? ` - Page ${pageNum}` : ''} | Green Eagle Pressure Washing</title>`);

    fs.writeFileSync(path.join(outputDir, filename), fullHtml);
    console.log(`Generated ${filename}`);
}
