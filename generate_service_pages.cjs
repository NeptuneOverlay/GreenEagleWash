const fs = require('fs');
const path = require('path');

// Service List from To-Do V2
const services = [
    { name: "Residential Washing", slug: "residential-pressure-washing" },
    { name: "House Washing", slug: "house-washing" },
    { name: "Roof Washing", slug: "roof-cleaning" },
    { name: "Fence Cleaning", slug: "fence-cleaning" },
    { name: "Deck and Patio", slug: "deck-patio-cleaning" },
    { name: "Driveway and Sidewalk", slug: "driveway-cleaning" },
    { name: "Gutter Cleaning", slug: "gutter-cleaning" },
    { name: "Commercial Services", slug: "commercial-pressure-washing" }
];

// Pool of images to cycle through (reusing the same pool as city pages for now, 
// ensuring we rename them to be "unique" per page as requested)
const imagePool = [
    "service-house-washing.jpg", "service-concrete.jpg", "service-deck.jpg", "service-roof.jpg",
    "hero-home.jpg", "IMG_4589.JPG", "IMG_3625.JPG", "IMG_6089.JPG"
];

const templateHeader = `
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{{SERVICE_NAME}} Raleigh NC | Green Eagle Exterior Cleaning</title>
    <meta name="description" content="Professional {{SERVICE_NAME}} in Raleigh, NC. We remove dirt, mold, and algae safely. Get a free quote today!">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="/style.css">
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
</head>
<body>
    <header class="header">
        <div class="container header-container">
            <a href="/index.html" class="logo-link">
                <img src="/logo.png" alt="Green Eagle Pressure Washing" class="nav-logo">
            </a>
            <nav class="nav">
                <ul class="nav-list">
                    <li><a href="/index.html">Home</a></li>
                    <li><a href="/index.html#services">Services</a></li>
                    <li><a href="/index.html#about">About</a></li>
                    <li><a href="/privacy-policy.html">Privacy Policy</a></li>
                    <li><a href="/terms-of-service.html">Terms of Service</a></li>
                    <li><a href="tel:9199519225" class="btn btn-primary">Call: (919) 951-9225</a></li>
                </ul>
            </nav>
            <button class="mobile-menu-btn" aria-label="Toggle menu">
                <span></span>
                <span></span>
                <span></span>
            </button>
        </div>
    </header>
`;

const templateFooter = `
    <footer class="footer" style="background-color: white; color: #333; border-top: 1px solid #eee;">
      <div class="container">
        <div class="footer-grid" style="grid-template-columns: 2fr 1fr 1fr 1.5fr; gap: 2rem;">
          <div class="footer-col">
            <img src="/logo.png" alt="Green Eagle Pressure Washing" style="width: 150px; margin-bottom: 1rem;">
            <p style="color: #555; font-size: 0.9rem; line-height: 1.6;">
              Green Eagle Pressure Washing is Raleigh's premier exterior cleaning service.
            </p>
          </div>
          <div class="footer-col">
             <h4 style="color: #333;">Quick Links</h4>
             <ul style="list-style: none; padding: 0;">
               <li><a href="/index.html" style="color: #555;">Home</a></li>
               <li><a href="/index.html#services" style="color: #555;">Services</a></li>
               <li><a href="/index.html#about" style="color: #555;">About Us</a></li>
               <li><a href="/privacy-policy.html" style="color: #555;">Privacy Policy</a></li>
               <li><a href="/terms-of-service.html" style="color: #555;">Terms of Service</a></li>
             </ul>
          </div>
          <div class="footer-col">
            <h4 style="color: #333;">Services</h4>
            <ul style="list-style: none; padding: 0;">
              <li><a href="/house-washing.html" style="color: #555;">House Washing</a></li>
              <li><a href="/index.html#services" style="color: #555;">Roof Cleaning</a></li>
              <li><a href="/index.html#services" style="color: #555;">Commercial</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h4 style="color: #333;">Contact Us</h4>
            <p style="color: #555; margin-bottom: 0.5rem;"><strong>Address:</strong><br>6712 Vernie Drive<br>Raleigh, NC 27616</p>
            <p style="color: #555; margin-bottom: 0.5rem;"><strong>Phone:</strong><br><a href="tel:9199519225" style="color: var(--color-primary); font-weight: bold;">(919) 951-9225</a></p>
          </div>
        </div>
        <div class="footer-areas" style="margin-top: 2rem; padding-top: 1rem; border-top: 1px solid #eee;">
          <h4 style="color: #333; font-size: 0.9rem; margin-bottom: 1rem;">Serving:</h4>
          <div class="area-links" style="display: flex; flex-wrap: wrap; gap: 0.5rem;">
            <a href="/pressure-washing-raleigh-nc/" class="area-pill">Raleigh, NC</a>
            <a href="/pressure-washing-garner-nc/" class="area-pill">Garner, NC</a>
            <a href="/pressure-washing-apex-nc/" class="area-pill">Apex, NC</a>
            <a href="/pressure-washing-wake-forest-nc/" class="area-pill">Wake Forest, NC</a>
            <!-- Link all cities -->
            <a href="/pressure-washing-cary-nc/" class="area-pill">Cary, NC</a>
          </div>
        </div>
      </div>
    </footer>
    <script type="module" src="/main.js"></script>
</body>
</html>
`;

const imagesDir = path.join(__dirname, 'public', 'images');
if (!fs.existsSync(imagesDir)) {
    fs.mkdirSync(imagesDir, { recursive: true });
}

let imgIndex = 0;
function getNextImage() {
    const img = imagePool[imgIndex % imagePool.length];
    imgIndex++;
    return img;
}

services.forEach(service => {
    const dirName = service.slug; // Assuming root level like /house-washing.html or dir /house-washing/index.html? 
    // User said "content content pages built using the exact structure".
    // Usually these are root files like `house-washing.html`.
    // But my city pages are dirs.
    // The current `house-washing.html` exists. I should OVERWRITE it.

    // Decide: File or Directory?
    // Existing: `house-washing.html`.
    // I'll stick to .html files for services to match existing pattern, unless user asked for slug?
    // "Residential Washing" -> `residential-pressure-washing.html`?
    // I'll create `.html` files in root.

    const filePath = path.join(__dirname, `${service.slug}.html`);

    const t1Title = `Why ${service.name} is Essential`;
    const t1Body = `${service.name} is more than just curb appeal. Over time, surfaces accumulate dirt, mold, and grime that can degrade materials. Our professional cleaning restores the look and extends the lifespan of your property elements.`;

    const t2Title = `Our ${service.name} Process`;
    const t2Body = `We use advanced, safe techniques tailored to the specific surface. Whether it's soft washing for delicate siding or pressure washing for durable concrete, we ensure a deep clean without damage.`;

    const t3Title = `Benefits of Professional ${service.name}`;
    const t3Body = `Save time and get superior results with Green Eagle. We have the equipment and expertise to tackle even the toughest stains, leaving your home looking brand new.`;

    const img1Name = `${service.slug}-1.jpg`;
    const img2Name = `${service.slug}-2.jpg`;
    const img3Name = `${service.slug}-3.jpg`;

    const content = `
    <main>
        <section class="hero" style="height: 60vh; min-height: 400px; position: relative;">
            <div class="hero-bg" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; z-index: -1;">
                <img src="/images/${img1Name}" alt="${service.name}" class="hero-img" style="width: 100%; height: 100%; object-fit: cover; filter: brightness(0.6);">
            </div>
            <div class="container hero-content text-center" style="position: relative; z-index: 1; padding-top: 100px;">
                <h1 class="hero-title" style="color: white; font-size: 3.5rem; text-transform: uppercase; font-family: var(--font-display);">${service.name.toUpperCase()}</h1>
                <div class="hero-btns" style="justify-content: center; margin-top: 2rem; display: flex; gap: 1rem;">
                    <a href="tel:9199519225" class="btn btn-primary btn-lg">Get a Free Quote</a>
                </div>
            </div>
        </section>

        <section class="page-content" style="padding: 4rem 0;">
            <div class="container" style="max-width: 900px;">
                
                <div class="content-block" style="margin-bottom: 3rem;">
                    <h2 style="font-size: 2rem; margin-bottom: 1rem;">${t1Title}</h2>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555;">${t1Body}</p>
                </div>
                <div class="media-block" style="margin-bottom: 3rem;">
                   <img src="/images/${img1Name}" alt="${t1Title}" style="width: 300px; height: 300px; object-fit: cover; display: block; margin: 0 auto; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.2);">
                </div>

                <div class="content-block" style="margin-bottom: 3rem;">
                    <h2 style="font-size: 2rem; margin-bottom: 1rem;">${t2Title}</h2>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555;">${t2Body}</p>
                </div>

                <div class="services-list" style="margin-bottom: 3rem; background: #f9f9f9; padding: 2rem; border-radius: 8px;">
                    <h3 style="margin-bottom: 1.5rem;">Our Exterior Services</h3>
                    <ul style="list-style: none; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>House Washing</li>
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>Roof Cleaning</li>
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>Concrete Cleaning</li>
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>Deck Restoration</li>
                    </ul>
                </div>

                <div class="media-block" style="margin-bottom: 3rem;">
                   <img src="/images/${img2Name}" alt="${t2Title}" style="width: 300px; height: 300px; object-fit: cover; display: block; margin: 0 auto; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.2);">
                </div>

                <div class="content-block" style="margin-bottom: 3rem;">
                    <h2 style="font-size: 2rem; margin-bottom: 1rem;">${t3Title}</h2>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555;">${t3Body}</p>
                </div>
                <div class="media-block" style="margin-bottom: 3rem;">
                   <img src="/images/${img3Name}" alt="${t3Title}" style="width: 300px; height: 300px; object-fit: cover; display: block; margin: 0 auto; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.2);">
                </div>

                <div class="content-conclusion" style="margin-bottom: 4rem; text-align: center;">
                    <h3 style="font-size: 1.8rem; margin-bottom: 1rem;">Expert ${service.name} in Raleigh</h3>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555; max-width: 700px; margin: 0 auto;">
                        Trust Green Eagle for top-quality results. We treat your property with respect and care.
                    </p>
                </div>

                <div class="cta-box" style="background: var(--color-primary); color: white; padding: 3rem; border-radius: 8px; text-align: center;">
                    <h3 style="font-family: var(--font-display); font-size: 2.5rem; margin-bottom: 1rem; text-transform: uppercase;">Ready to restore your curb appeal?</h3>
                    <h4 style="font-size: 2rem; margin-bottom: 2rem;">Call Now</h4>
                    <a href="tel:9199519225" class="btn btn-white btn-lg" style="font-size: 1.5rem;">(919) 951-9225</a>
                </div>

            </div>
        </section>
    </main>
  `;

    const htmlContent = templateHeader.replace('{{SERVICE_NAME}}', service.name) + content + templateFooter;
    fs.writeFileSync(filePath, htmlContent);
    console.log(`Generated ${filePath}`);

    // Image handling
    const tasks = [
        { src: getNextImage(), dest: img1Name },
        { src: getNextImage(), dest: img2Name },
        { src: getNextImage(), dest: img3Name }
    ];

    tasks.forEach(task => {
        let srcPath = path.join(__dirname, 'public', task.src);
        if (!fs.existsSync(srcPath)) {
            srcPath = path.join(__dirname, 'public', 'content_images', task.src);
        }
        // Simplification logic
        let foundPath = null;
        if (fs.existsSync(path.join(__dirname, 'public', task.src))) foundPath = path.join(__dirname, 'public', task.src);
        else if (fs.existsSync(path.join(__dirname, 'public', 'content_images', task.src))) foundPath = path.join(__dirname, 'public', 'content_images', task.src);

        if (foundPath) {
            fs.copyFileSync(foundPath, path.join(imagesDir, task.dest));
        }
    });

});
console.log("Service pages generated.");
