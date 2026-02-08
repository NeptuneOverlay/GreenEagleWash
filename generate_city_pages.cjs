const fs = require('fs');
const path = require('path');

const cities = [
    "Raleigh", "Garner", "Clayton", "Knightdale", "Smithfield",
    "Four Oaks", "Holly Springs", "Cary", "Fuquay-Varina", "Willow Springs",
    "Apex", "Wake Forest"
];

// Pool of images to cycle through
const imagePool = [
    "IMG_6089.JPG", "IMG_4589.JPG", "IMG_3605.JPG", "IMG_3625.JPG",
    "IMG_6439.jpeg", "hero-home.jpg", "service-house-washing.jpg", "service-concrete.jpg",
    "service-roof.jpg", "service-deck.jpg"
];
// Note: In a real scenario we'd use all 30+ images in content_images. 
// For now we cycle these to ensure "uniqueness" in naming at least.

const templateHeader = `
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Pressure Washing {{CITY}} NC | Green Eagle Exterior Cleaning</title>
    <meta name="description" content="Top-rated pressure washing and soft washing in {{CITY}}, NC. Safe, effective cleaning for siding, roofs, and driveways.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../style.css">
    <link rel="icon" type="image/svg+xml" href="../vite.svg" />
</head>
<body>
    <header class="header">
        <div class="container header-container">
            <!-- Logo -->
            <a href="../index.html" class="logo-link">
                <img src="../logo.png" alt="Green Eagle Pressure Washing" class="nav-logo">
            </a>

            <!-- Navigation -->
            <nav class="nav">
                <ul class="nav-list">
                    <li><a href="../index.html">Home</a></li>
                    <li><a href="../index.html#services">Services</a></li>
                    <li><a href="../projects.html">Projects</a></li>
                    <li><a href="../index.html#about">About</a></li>
                    <li><a href="../privacy-policy.html">Privacy Policy</a></li>
                    <li><a href="../terms-of-service.html">Terms of Service</a></li>
                </ul>
            </nav>

            <!-- CTA -->
            <a href="tel:9199519225" class="btn btn-primary header-cta">Call: (919) 951-9225</a>

            <button class="mobile-menu-btn" aria-label="Toggle menu">
                <span></span>
                <span></span>
                <span></span>
            </button>
        </div>
    </header>
`;

const templateFooter = `
    <footer class="footer">
      <div class="container">
        <div class="footer-grid">
          <!-- Logo & About Column -->
          <div class="footer-col">
            <img src="../logo.png" alt="Green Eagle Pressure Washing" style="width: 150px; margin-bottom: 1rem;">
            <h4 style="color: #333; font-size: 1rem; margin-bottom: 0.5rem; text-transform: uppercase;">About Us</h4>
            <p style="color: #555; font-size: 0.9rem; line-height: 1.6;">
              Green Eagle Pressure Washing is Raleigh's premier exterior cleaning service. We specialize in soft washing,
              pressure washing, and roof cleaning to restore your home's beauty safely and effectively.
            </p>
          </div>

          <!-- Quick Links -->
          <div class="footer-col">
             <h4 style="color: #333;">Quick Links</h4>
             <ul style="list-style: none; padding: 0;">
               <li><a href="../index.html" style="color: #555;">Home</a></li>
               <li><a href="../index.html#services" style="color: #555;">Services</a></li>
               <li><a href="../projects.html" style="color: #555;">Projects</a></li>
               <li><a href="../index.html#about" style="color: #555;">About Us</a></li>
               <li><a href="../privacy-policy.html" style="color: #555;">Privacy Policy</a></li>
               <li><a href="../terms-of-service.html" style="color: #555;">Terms of Service</a></li>
             </ul>
          </div>

          <!-- Services Column -->
          <div class="footer-col">
            <h4 style="color: #333;">Services</h4>
            <ul style="list-style: none; padding: 0;">
              <li><a href="../house-washing.html" style="color: #555;">House Washing</a></li>
              <li><a href="../index.html#services" style="color: #555;">Roof Cleaning</a></li>
              <li><a href="../index.html#services" style="color: #555;">Concrete Cleaning</a></li>
              <li><a href="../index.html#services" style="color: #555;">Deck Restoration</a></li>
              <li><a href="../index.html#services" style="color: #555;">Commercial</a></li>
            </ul>
          </div>

          <!-- Contact Column -->
          <div class="footer-col">
            <h4 style="color: #333;">Contact Us</h4>
            <p style="color: #555; margin-bottom: 0.5rem;"><strong>Address:</strong><br>6712 Vernie Drive<br>Raleigh, NC 27616</p>
            <p style="color: #555; margin-bottom: 0.5rem;"><strong>Phone:</strong><br><a href="tel:9199519225" style="color: var(--color-primary); font-weight: bold;">(919) 951-9225</a></p>
            <p style="color: #555;"><strong>Email:</strong><br>greeneaglewashingllc@gmail.com</p>
          </div>
        </div>

        <div class="footer-areas" style="margin-top: 2rem; padding-top: 1rem; border-top: 1px solid #eee;">
          <h4 style="color: #333; font-size: 0.9rem; margin-bottom: 1rem;">Serving:</h4>
          <div class="area-links" style="display: flex; flex-wrap: wrap; gap: 0.5rem;">
            <a href="../pressure-washing-raleigh-nc/" class="area-pill">Raleigh, NC</a>
            <a href="../pressure-washing-garner-nc/" class="area-pill">Garner, NC</a>
            <a href="../pressure-washing-clayton-nc/" class="area-pill">Clayton, NC</a>
            <a href="../pressure-washing-knightdale-nc/" class="area-pill">Knightdale, NC</a>
            <a href="../pressure-washing-smithfield-nc/" class="area-pill">Smithfield, NC</a>
            <a href="../pressure-washing-four-oaks-nc/" class="area-pill">Four Oaks, NC</a>
            <a href="../pressure-washing-holly-springs-nc/" class="area-pill">Holly Springs, NC</a>
            <a href="../pressure-washing-cary-nc/" class="area-pill">Cary, NC</a>
            <a href="../pressure-washing-fuquay-varina-nc/" class="area-pill">Fuquay-Varina, NC</a>
            <a href="../pressure-washing-willow-springs-nc/" class="area-pill">Willow Springs, NC</a>
            <a href="../pressure-washing-apex-nc/" class="area-pill">Apex, NC</a>
            <a href="../pressure-washing-wake-forest-nc/" class="area-pill">Wake Forest, NC</a>
          </div>
        </div>
        <div class="footer-bottom" style="border-top: 1px solid #eee; margin-top: 2rem; padding-top: 2rem; color: #777;">
          <p>&copy; 2026 Green Eagle Pressure Washing LLC. All rights reserved.</p>
        </div>
      </div>
    </footer>
    <script type="module" src="../main.js"></script>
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

cities.forEach(city => {
    const slugCity = city.toLowerCase().replace(/ /g, '-');
    const dirName = `pressure-washing-${slugCity}-nc`;
    const dirPath = path.join(__dirname, dirName);

    if (!fs.existsSync(dirPath)) {
        fs.mkdirSync(dirPath, { recursive: true });
    }

    // Define unique content
    const t1Title = `Why Pressure Washing is Vital in ${city}`;
    const t1Body = `Living in ${city}, you know how quickly the weather can turn on your home's exterior. The combination of humidity and regional foliage means that siding and driveways don't stay clean for long. Regular professional cleaning isn't just about looks—it's about protecting your biggest investment from long-term decay caused by algae and mold.`;

    const t2Title = `HOA Compliance in ${city}`;
    const t2Body = `Many neighborhoods in ${city} have strict HOA guidelines regarding home appearance. A dirty roof or green-stained siding can lead to warning letters and fines. Green Eagle helps you stay compliant and keep your property value high with safe, approved soft washing methods that satisfy even the strictest associations.`;

    const t3Title = `Battling ${city}'s Seasonal Pollen`;
    const t3Body = `Every spring, ${city} is coated in a layer of yellow pollen that seems impossible to escape. It settles on decks, porches, and siding, creating a sticky mess that can be tracked indoors. Our seasonal wash packages are designed specifically for this local challenge, rinsing away allergens and leaving your outdoor living spaces fresh and usable again.`;

    // Image filenames
    const img1Name = `${slugCity}-house-wash-1.jpg`;
    const img2Name = `${slugCity}-driveway-2.jpg`;
    const img3Name = `${slugCity}-softwash-3.jpg`;

    // Layout Construction
    const content = `
    <main>
        <section class="hero-split">
            <div class="container" style="display: flex; max-width: 1200px; margin: 0 auto; padding: 0 1.5rem; align-items: center; gap: 4rem;">
                <!-- Left: Large Hero Image -->
                <div class="col-left" style="flex: 1;">
                     <img src="../images/${img1Name}" alt="Pressure Washing ${city} NC" class="hero-main-image" style="width: 100%; border-radius: 12px; box-shadow: 0 20px 40px rgba(0,0,0,0.15);">
                </div>

                <!-- Right: White Content Card -->
                <div class="col-right" style="flex: 1; display: flex; justify-content: flex-end;">
                    <div class="hero-card" style="background: white; padding: 3rem; border-radius: 16px; box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1); width: 100%;">
                        <!-- Refactored Hero Title -->
                        <h1>
                            <span style="display: block; font-size: 1.5rem; color: #333; margin-bottom: 0.5rem; letter-spacing: 2px; font-weight: 700; font-family: 'Oswald', sans-serif;">GREEN EAGLE</span>
                            <span class="text-green" style="font-size: 3.5rem; line-height: 1; display: block; color: #4CAF50; font-family: 'Oswald', sans-serif; font-weight: 700;">PRESSURE WASHING</span>
                        </h1>
                        <p style="font-size: 1.1rem; color: #666; margin-bottom: 2rem; line-height: 1.6;">
                            Top-rated exterior cleaning in <strong>${city}, NC</strong>. Restore your home's curb appeal with our safe, effective Soft Washing technology.
                        </p>

                        <div class="hero-btns" style="display: flex; gap: 1rem; margin-bottom: 2rem;">
                            <a href="tel:9199519225" class="btn btn-primary btn-lg" style="background: #4CAF50; color: white; padding: 0.8rem 1.8rem; border-radius: 6px; font-weight: 700; text-decoration: none; text-transform: uppercase;">Get a Free Quote</a>
                            <a href="../projects.html" class="btn btn-outline" style="background: white; border: 2px solid #ddd; color: #333; padding: 0.8rem 1.8rem; border-radius: 6px; font-weight: 700; text-decoration: none; text-transform: uppercase;">View Work</a>
                        </div>

                        <!-- Trust Badges / Pills -->
                        <div class="hero-info-row" style="display: flex; gap: 1rem; padding-top: 1.5rem; border-top: 1px solid #eee; align-items: center;">
                             <!-- Review Bubble -->
                             <div class="info-bubble review-bubble" style="box-shadow: 0 4px 12px rgba(0,0,0,0.08); border: 1px solid #eee; padding: 0.5rem 1rem; border-radius: 50px; display: flex; align-items: center; gap: 10px; background: white;">
                                <div class="bubble-icon google-icon" style="display: flex; align-items: center; font-family: 'Product Sans', Arial, sans-serif; font-weight: bold; font-size: 1.1rem;">
                                  <span class="blue" style="color: #4285F4;">G</span>
                                  <span class="red" style="color: #EA4335;">o</span>
                                  <span class="yellow" style="color: #FBBC05;">o</span>
                                  <span class="blue" style="color: #4285F4;">g</span>
                                  <span class="green" style="color: #34A853;">l</span>
                                  <span class="red" style="color: #EA4335;">e</span>
                                </div>
                                <div class="bubble-text" style="line-height: 1.2;">
                                  <div style="font-weight: 700; font-size: 0.85rem; color: #333;">5.0 Rating</div>
                                  <div style="font-size: 0.75rem; color: #777;">150+ Reviews</div>
                                </div>
                                <div class="stars-static" style="color: #FFC107; font-size: 1rem;">★★★★★</div>
                             </div>

                             <!-- Location Pill -->
                             <div style="display: flex; align-items: center; gap: 8px; background: #f0f9ff; padding: 0.5rem 1rem; border-radius: 50px;">
                                <span style="color: #2196F3; font-size: 1.1rem;">📍</span>
                                <div style="font-weight: 600; font-size: 0.85rem; color: #0288D1;">Serving ${city}</div>
                             </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="page-content" style="padding: 4rem 0;">
            <div class="container" style="max-width: 900px; margin: 0 auto; padding: 0 1.5rem;">
                
                <!-- Topic 1 -->
                <div class="content-block" style="margin-bottom: 3rem;">
                    <h2 style="font-size: 2rem; margin-bottom: 1rem; color: #333;">${t1Title}</h2>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555;">${t1Body}</p>
                </div>

                <!-- Image 1 -->
                <div class="media-block" style="margin-bottom: 3rem;">
                   <img src="../images/${img1Name}" alt="${t1Title}" style="width: 100%; max-width: 800px; height: auto; max-height: 400px; object-fit: cover; display: block; margin: 0 auto; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.1);">
                </div>

                <!-- Topic 2 -->
                <div class="content-block" style="margin-bottom: 3rem;">
                    <h2 style="font-size: 2rem; margin-bottom: 1rem;">${t2Title}</h2>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555;">${t2Body}</p>
                </div>

                <!-- Services List (Topic 2 Sub-section) -->
                <div class="services-list" style="margin-bottom: 3rem; background: #f9f9f9; padding: 2rem; border-radius: 8px;">
                    <h3 style="margin-bottom: 1.5rem;">Our Services for ${city} Residents</h3>
                    <ul style="list-style: none; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>House Washing</li>
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>Roof Cleaning</li>
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>Driveway Cleaning</li>
                        <li style="padding-left: 1.5rem; position: relative;"><span style="color: var(--color-primary); position: absolute; left: 0;">✔</span>Deck & Fence Restoration</li>
                    </ul>
                </div>

                <!-- Image 2 -->
                <div class="media-block" style="margin-bottom: 3rem;">
                   <img src="../images/${img2Name}" alt="${t2Title}" style="width: 100%; max-width: 600px; height: 300px; object-fit: cover; display: block; margin: 0 auto; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.2);">
                </div>

                <!-- Topic 3 -->
                <div class="content-block" style="margin-bottom: 3rem;">
                    <h2 style="font-size: 2rem; margin-bottom: 1rem;">${t3Title}</h2>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555;">${t3Body}</p>
                </div>

                <!-- Image 3 -->
                <div class="media-block" style="margin-bottom: 3rem;">
                   <img src="../images/${img3Name}" alt="${t3Title}" style="width: 100%; max-width: 600px; height: 300px; object-fit: cover; display: block; margin: 0 auto; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.2);">
                </div>

                <!-- Conclusion -->
                <div class="content-conclusion" style="margin-bottom: 4rem; text-align: center;">
                    <h3 style="font-size: 1.8rem; margin-bottom: 1rem;">Trust Green Eagle for Your ${city} Property</h3>
                    <p style="font-size: 1.1rem; line-height: 1.8; color: #555; max-width: 700px; margin: 0 auto;">
                        We are committed to delivering the best exterior cleaning results in ${city}. Don't let dirt and grime diminish your home's appeal. Contact us today for a fast, friendly quote.
                    </p>
                </div>

                <!-- CTA Block -->
                <div class="cta-box" style="background: var(--color-primary); color: white; padding: 3rem; border-radius: 8px; text-align: center;">
                    <h3 style="font-family: var(--font-display); font-size: 2.5rem; margin-bottom: 1rem; text-transform: uppercase;">Ready to restore your curb appeal?</h3>
                    <h4 style="font-size: 2rem; margin-bottom: 2rem;">Call Now</h4>
                    <a href="tel:9199519225" class="btn btn-white btn-lg" style="font-size: 1.5rem; color: white; border: 2px solid white; padding: 1rem 2rem; border-radius: 5px; text-decoration: none;">(919) 951-9225</a>
                </div>

            </div>
        </section>
    </main>
  `;

    const htmlContent = templateHeader + content + templateFooter;
    fs.writeFileSync(path.join(dirPath, 'index.html'), htmlContent);
    console.log(`Generated ${dirName}/index.html`);

    // Handle Images
    // Copy 3 unique images
    const tasks = [
        { src: getNextImage(), dest: img1Name },
        { src: getNextImage(), dest: img2Name },
        { src: getNextImage(), dest: img3Name }
    ];

    tasks.forEach(task => {
        // Try public/ then public/content_images/ if not found
        let srcPath = path.join(__dirname, 'public', task.src);
        if (!fs.existsSync(srcPath)) {
            srcPath = path.join(__dirname, 'content_images', task.src); // wait, content_images is inside public?
        }
        // Check public/content_images relative to root? No, `list_dir` showed `public/content_images`.
        // So `path.join(__dirname, 'public', 'content_images', task.src)`
        // My pool has mixed names.
        // I need to be smarter about finding the file.

        // Simplification: Check both possible locations
        let foundPath = null;
        if (fs.existsSync(path.join(__dirname, 'public', task.src))) foundPath = path.join(__dirname, 'public', task.src);
        else if (fs.existsSync(path.join(__dirname, 'public', 'content_images', task.src))) foundPath = path.join(__dirname, 'public', 'content_images', task.src);

        if (foundPath) {
            fs.copyFileSync(foundPath, path.join(imagesDir, task.dest));
        } else {
            console.warn(`  Warning: Source image not found: ${task.src}`);
        }
    });

});

console.log("Done generation.");
