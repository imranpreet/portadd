# Portfolio Setup Guide - Simranpreet Kaur

## 🎉 Your Portfolio is Ready!

Your professional portfolio has been created with all your information from your resume.

## 📋 What's Included

### Personal Information ✅
- Name: Simranpreet Kaur
- Title: Full-Stack Web Developer
- Email: simranpreet24@navgurukul.org
- Education: BCA (91%) - Akal College, Eternal University

### Projects ✅
1. Hospital Management System (Full-Stack)
2. World Countries Data Visualization
3. Expense Tracker (Full-Stack)
4. Recipe Manager (React & APIs)
5. Data Dashboard (JavaScript & Chart.js)

### Experience ✅
- NavGurukul Training (April 2030 - Present)
- 60+ projects in HTML, CSS, JavaScript, React, Bootstrap, Python, SQL
- Full BCA Scholarship

### Technical Skills ✅
- **Languages**: HTML5, CSS3, JavaScript, Python
- **Frameworks**: React, Bootstrap, Chart.js, JSX
- **Tools**: Git, GitHub, Notion, Slack, Netlify
- **Database**: PostgreSQL
- **Other**: API Integration, Responsive Design, DOM Manipulation, Agile Collaboration

## 🚀 Quick Start

### Currently Running
Your portfolio is already running at: **http://localhost:8000**

You can view it in the Simple Browser tab in VS Code.

### To Run Again Later
```bash
cd /home/sama/Desktop/portfolio
python3 -m http.server 8000
```

Then open: http://localhost:8000 in your browser

## ✏️ Next Steps - What You Need to Do

### 1. Add Project Links (IMPORTANT!)

Open `index.html` and find each project section. Replace `#` with your actual links:

**Example for Hospital Management System:**
```html
<div class="project-links">
    <a href="https://your-hospital-app.netlify.app" class="project-link" target="_blank">
        <i class="fas fa-external-link-alt"></i> Live Demo
    </a>
    <a href="https://github.com/your-username/hospital-management" class="project-link" target="_blank">
        <i class="fab fa-github"></i> Repo Link
    </a>
</div>
```

Do this for all 5 projects!

### 2. Update Social Media Links

In `index.html`, find and update:

```html
<!-- In Hero Section -->
<div class="social-links">
    <a href="YOUR_LINKEDIN_URL" target="_blank" aria-label="LinkedIn">
    <a href="YOUR_GITHUB_URL" target="_blank" aria-label="GitHub">
    <a href="mailto:simranpreet24@navgurukul.org" aria-label="Email">
    <a href="YOUR_PORTFOLIO_URL" target="_blank" aria-label="Portfolio">
</div>

<!-- In Contact Section -->
<div class="contact-item">
    <i class="fab fa-linkedin"></i>
    <a href="YOUR_LINKEDIN_URL" target="_blank">LinkedIn Profile</a>
</div>
<div class="contact-item">
    <i class="fab fa-github"></i>
    <a href="YOUR_GITHUB_URL" target="_blank">GitHub Profile</a>
</div>
```

### 3. Test Everything

- ✅ Click all navigation links
- ✅ Test hamburger menu on mobile
- ✅ Try the contact form
- ✅ Check all project links work
- ✅ Test on different screen sizes

## 🌐 Deploy Your Portfolio

### Option 1: Netlify (Easiest - Recommended)

1. **Create GitHub Repository**
   ```bash
   cd /home/sama/Desktop/portfolio
   git init
   git add .
   git commit -m "My professional portfolio"
   ```

2. **Push to GitHub**
   - Create new repo on GitHub
   - Copy the commands GitHub gives you
   - Run them in terminal

3. **Deploy on Netlify**
   - Go to https://www.netlify.com/
   - Sign up with GitHub
   - Click "Add new site" → "Import an existing project"
   - Select your repository
   - Click "Deploy"
   - Your site will be live in 2 minutes!

### Option 2: GitHub Pages

1. Create repository named: `your-username.github.io`
2. Push your code
3. Go to Settings → Pages
4. Select main branch
5. Site will be live at: https://your-username.github.io

## 🎨 Design Features

### Professional Elements
- ✅ Clean, corporate blue color scheme (#0066cc)
- ✅ Gradient hero section
- ✅ Timeline for experience
- ✅ Badge system (Current, Education)
- ✅ Icon-enhanced sections
- ✅ Smooth animations
- ✅ Responsive design (mobile-friendly)
- ✅ Custom scrollbar
- ✅ Hover effects

### Interactive Features
- ✅ Smooth scroll navigation
- ✅ Active nav highlighting
- ✅ Mobile hamburger menu
- ✅ Typing effect on subtitle
- ✅ Form validation
- ✅ Scroll-to-top button
- ✅ Fade-in animations

## 📱 Mobile Optimization

Your portfolio is fully responsive:
- Desktop: Full layout
- Tablet: Adjusted grid
- Mobile: Single column, hamburger menu

Test it by resizing your browser window!

## 🔧 Customization

### Change Colors
Edit `styles.css`, look for:
```css
:root {
    --primary-color: #0066cc;      /* Change this */
    --secondary-color: #00509e;    /* And this */
    --accent-color: #0099ff;       /* And this */
}
```

### Add More Projects
Copy a project card in `index.html` and paste it below. Update the content.

### Update Text
All text is in `index.html`. Just find and replace!

## ❓ Troubleshooting

**Portfolio not showing?**
- Make sure server is running: `python3 -m http.server 8000`
- Check the URL: http://localhost:8000

**Changes not appearing?**
- Hard refresh: Ctrl+Shift+R (Linux) or Cmd+Shift+R (Mac)
- Clear browser cache

**Links not working?**
- Make sure you replaced `#` with actual URLs
- Check links start with `https://`

## 📞 Need Help?

If you need to make changes:
1. Open the file in VS Code
2. Make your changes
3. Save (Ctrl+S)
4. Refresh browser (F5)

## 🎯 Files Overview

- **index.html** - All content (text, projects, links)
- **styles.css** - All styling (colors, layout, animations)
- **script.js** - All interactivity (menu, forms, animations)
- **README.md** - Documentation
- **SETUP_GUIDE.md** - This file!

## ✨ You're All Set!

Your professional portfolio is ready to showcase your skills and projects. 

**Remember to:**
1. Add your project links
2. Update social media URLs
3. Test everything
4. Deploy to Netlify or GitHub Pages

Good luck with your job search! 🚀

---

**Portfolio Created for Simranpreet Kaur**  
Date: December 22, 2025
