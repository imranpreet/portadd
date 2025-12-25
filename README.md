# Simranpreet Kaur - Portfolio Website

A professional, responsive portfolio website showcasing my skills, projects, and experience as a Full-Stack Web Developer.

## 🌟 Features

- **Modern Professional Design**: Clean, corporate UI with blue gradient colors and smooth animations
- **Fully Responsive**: Works perfectly on desktop, tablet, and mobile devices
- **Interactive Elements**: 
  - Smooth scrolling navigation with active states
  - Animated project cards with hover effects
  - Contact form with validation
  - Scroll-to-top button
  - Typing effect on hero section
  - Timeline for experience section
  
- **Sections Included**:
  - Hero/Home with introduction
  - About section with background and education
  - Technical Skills organized by category with icons
  - Featured Projects (5 projects) with live demos and GitHub links
  - Experience & Education timeline with badges
  - Achievements section
  - Contact form with social media links

## 🚀 Technologies Used

- **HTML5** - Semantic markup
- **CSS3** - Modern styling with flexbox/grid, CSS variables, animations, gradients
- **JavaScript** - Interactive features and DOM manipulation
- **Font Awesome** - Icons for UI elements

## 📦 Project Structure

```
portfolio/
├── index.html          # Main HTML file
├── styles.css          # All CSS styles (professional theme)
├── script.js           # JavaScript functionality
└── README.md          # This file
```

## 🎨 Color Scheme

The portfolio uses a professional blue color palette:
- Primary: #0066cc (Corporate Blue)
- Secondary: #00509e (Deep Blue)
- Accent: #0099ff (Bright Blue)
- Success: #10b981 (Green for badges)

## 📝 Projects Included

Based on your resume, the following projects are showcased:

1. **Hospital Management System (Full-Stack)**
   - React, JavaScript, HTML, CSS, API, Database
   - Patient records, doctor schedules, appointments management

2. **World Countries Data**
   - JavaScript, Chart.js, Netlify
   - Data visualization for 250+ countries

3. **Expense Tracker (Full-Stack)**
   - React, JavaScript, HTML, CSS, API, Database
   - Track, add, and analyze expenses

4. **Recipe Manager**
   - React, APIs, Bootstrap
   - Recipe management with API integration

5. **Data Dashboard**
   - JavaScript, Chart.js
   - Interactive data visualization

## 🛠️ How to Update

### Add Your Project Links

In `index.html`, find each project card and update the `href` attributes:

```html
<div class="project-links">
    <a href="YOUR_LIVE_DEMO_URL" class="project-link" target="_blank">
        <i class="fas fa-external-link-alt"></i> Live Demo
    </a>
    <a href="YOUR_GITHUB_REPO_URL" class="project-link" target="_blank">
        <i class="fab fa-github"></i> Repo Link
    </a>
</div>
```

### Update Social Media Links

In the Hero section and Contact section, update:
- LinkedIn URL
- GitHub URL
- Portfolio URL (currently: simranpreet24@navgurukul.org)

## 🌐 How to Run Locally

1. Open terminal in the project folder
2. Run a local server:
   ```bash
   python3 -m http.server 8000
   ```
3. Open browser and go to: `http://localhost:8000`

## 🚀 Deployment Options

### Option 1: Netlify (Recommended)

### Option 1: Netlify (Recommended)

1. Create a GitHub repository and push your code:
   ```bash
   git init
   git add .
   git commit -m "Initial portfolio commit"
   git remote add origin YOUR_GITHUB_REPO_URL
   git push -u origin main
   ```

2. Go to [Netlify](https://www.netlify.com/)
3. Click "Add new site" → "Import an existing project"
4. Connect your GitHub repository
5. Deploy!

Your site will be live at: `https://your-site-name.netlify.app`

### Option 2: GitHub Pages

1. Create a GitHub repository named `your-username.github.io`
2. Push your code to the repository
3. Go to Settings → Pages
4. Select the main branch as source
5. Your site will be live at: `https://your-username.github.io`

### Option 3: Vercel

1. Push code to GitHub
2. Go to [Vercel](https://vercel.com/)
3. Import your repository
4. Deploy automatically

## � Contact Form Integration

The contact form currently shows a success notification. To make it functional:

### Option 1: EmailJS (Free)
```javascript
// In script.js, replace the form submission with EmailJS
emailjs.send('service_id', 'template_id', {
    from_name: name,
    from_email: email,
    message: message
});
```

### Option 2: Formspree (Free)
```html
<!-- Update form tag in index.html -->
<form action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
```

## ✅ Pre-Launch Checklist

- [ ] Update all project links with GitHub URLs
- [ ] Add live demo links for deployed projects
- [ ] Update LinkedIn profile URL
- [ ] Update GitHub profile URL
- [ ] Test contact form functionality
- [ ] Review all text content for accuracy
- [ ] Test on mobile devices
- [ ] Test on different browsers (Chrome, Firefox, Safari)
- [ ] Check all links work
- [ ] Optimize images (if you add any)

## 🎯 Key Information from Your Resume

**Education:**
- Bachelor of Computer Applications (BCA) - 91%
- Akal College of Engineering & Technology, Eternal University
- Baru Sahib, Himachal Pradesh

**Experience:**
- NavGurukul, Himachal Pradesh (April 2030 - Present)
- 60+ projects training in modern web technologies
- Full BCA scholarship recipient

**Contact:**
- Email: simranpreet24@navgurukul.org
- Portfolio: simranpreet24@navgurukul.org

## 💡 Optional Enhancements

- Add actual project screenshots in project cards
- Create a blog section
- Add testimonials from peers/mentors
- Implement dark mode toggle
- Add Google Analytics
- Create a downloadable resume PDF
- Add more animations
- Include a skills proficiency indicator

## 🎨 Design Features

- Professional blue color scheme
- Gradient hero section
- Timeline for experience
- Badge system for current role and education
- Icon-enhanced skill categories
- Hover effects on all interactive elements
- Smooth scroll animations
- Custom scrollbar styling
- Responsive navigation with hamburger menu

## 📱 Mobile Optimization

- Hamburger menu for mobile navigation
- Responsive grid layouts
- Touch-friendly buttons and links
- Optimized font sizes
- Stacked layouts on small screens

## 🔧 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 📄 License

This is a personal portfolio project. Feel free to use it as inspiration for your own portfolio!

---

**Built with ❤️ by Simranpreet Kaur**  
Full-Stack Web Developer | React Enthusiast | Problem Solver

For any questions or collaboration opportunities, feel free to reach out at simranpreet24@navgurukul.org

