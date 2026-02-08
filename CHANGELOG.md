# Green Eagle Pressure Washing - Project Changelog

> **Purpose**: This is a permanent, append-only log of all changes made to this project. Each entry includes a timestamp, summary, and detailed notes. This file is NEVER deleted or modified - only appended to. Use this as a knowledge base to understand project history.

---

## 2026-02-07 23:45 EST - Service & Project Thumbnail Image Fixes

### Summary
Fixed all broken thumbnail images across the services section and project pages by replacing non-existent image paths with actual available images from the `/public/images/` subfolders.

### Problem
- Service cards in `index.html` were using `./public/images/` paths which don't work with Vite (Vite serves `/public` at root)
- Project pages (projects.html through projects-5.html) referenced many non-existent images like `cary-house-wash-1.jpg`, `clayton-house-wash-1.jpg`, etc.

### Solution
1. Audited available images in `/public/images/` subfolders:
   - **house/**: `apex-house-wash-1.jpg`, `apex-softwash-3.jpg` (2 usable JPGs)
   - **deck/**: `deck-patio-cleaning-1.jpg`, `deck-patio-cleaning-2.jpg`, `deck-patio-cleaning-3.jpg`
   - **fence/**: `fence-cleaning-1.jpg`, `fence-cleaning-2.jpg`
   - **driveway/**: Many JPGs including `driveway-cleaning-1/2/3.jpg`, `apex-driveway-2.jpg`, `cary-driveway-2.jpg`, `clayton-driveway-2.jpg`, `four-oaks-driveway-2.jpg`, `fuquay-varina-driveway-2.jpg`, `garner-driveway-2.jpg`, `holly-springs-driveway-2.jpg`

2. Changed all image paths from `./public/images/` to `/images/` for Vite compatibility

3. Replaced non-existent images with available ones across all files

### Files Modified
- `index.html` - 8 service card images
- `projects.html` - 12 project card images
- `projects-2.html` - 12 project card images
- `projects-3.html` - 12 project card images
- `projects-4.html` - 3 project card images

### Technical Notes
- Vite serves the `/public` folder at the root URL, so `/images/foo.jpg` maps to `/public/images/foo.jpg`
- The path `./public/images/` is incorrect and causes 404s

---

## 2026-02-07 22:25 EST - Footer Uniform Padding

### Summary
Added container padding to footer to ensure consistent spacing from screen edges, matching other sections.

### Solution
Added CSS rule:
```css
.footer .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 3rem;
}
```

### Files Modified
- `style.css` - Added `.footer .container` rule

---

## 2026-02-07 22:20 EST - Happy Customers Section Profile Pictures

### Summary
Added overlapping avatar bubbles to the rating pill and individual profile pictures to testimonial cards.

### Solution
1. Added HTML for avatar stack in rating pill using `randomuser.me` placeholder images
2. Added profile pictures next to author names in testimonial cards
3. Created new CSS classes: `.avatar-stack`, `.avatar-bubble`, `.author-avatar`, `.author-info`

### Files Modified
- `index.html` - Testimonials section HTML structure
- `style.css` - New avatar styling rules

---

## 2026-02-07 22:00 EST - Testimonials Section Reordering & Background Colors

### Summary
Moved Happy Customers (Testimonials) section above Professional Services section while maintaining alternating green/white background pattern.

### Changes
1. Moved testimonials section HTML to after About section
2. Deleted duplicate testimonials section
3. Swapped CSS background colors:
   - About: Green background
   - Testimonials: Green background, white text
   - Services: Light background, green header text

### Files Modified
- `index.html` - Section ordering
- `style.css` - Background color assignments

---

## 2026-02-07 21:30 EST - Services & Testimonials Container Padding

### Summary
Added container padding to Services and Testimonials sections to prevent content from touching screen edges.

### Solution
Added CSS rules for both sections:
```css
.services .container,
.testimonials .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 3rem;
}
```

### Files Modified
- `style.css`

---

## 2026-02-07 21:00 EST - About Section Restoration

### Summary
Restored About section to match design goal: green background with white text, image with shadow only (no border).

### Changes
1. Removed white card container - text displays directly on green background
2. Changed all text to white for contrast
3. Styled image with shadow only, removed green border
4. Added container padding for proper inset from screen edges

### Files Modified
- `index.html` - Changed `.about-card` class to `.about-text`
- `style.css` - Complete restyle of About section CSS

---

