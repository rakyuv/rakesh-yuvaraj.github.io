;;; publish.el --- Build the website  -*- lexical-binding: t; -*-

(require 'ox-publish)

(defvar my-site-root
  (file-name-directory
   (or load-file-name buffer-file-name default-directory)))

;; Left column: table of contents
(defvar my-site-preamble
  "<nav class=\"sidebar\">
  <a class=\"brand\" href=\"index.html\">Rakesh Yuvaraj</a>
  <ul>
    <li><a href=\"index.html\">About</a></li>
    <li><a href=\"publications.html\">Publications</a></li>
    <li><a href=\"achievements.html\">Achievements</a></li>
    <li><a href=\"students.html\">Students</a></li>
  </ul>
</nav>")

;; Right column: side panel (photo and details), then the footer
(defvar my-site-postamble
  "<aside class=\"side-panel\">
  <img class=\"side-photo\" src=\"assets/img/photo.jpg\" alt=\"Photo of Rakesh Yuvaraj\">
  <h2 class=\"side-name\">Rakesh Yuvaraj</h2>
  <p class=\"side-role\">Researcher in climate change</p>
  <p class=\"side-affil\">[Institution, city]</p>
  <ul class=\"side-links\">
    <li><a href=\"mailto:you@example.org\">Email</a></li>
    <li><a href=\"https://orcid.org/0000-0000-0000-0000\">ORCID</a></li>
    <li><a href=\"https://hal.science/\">HAL</a></li>
    <li><a href=\"https://www.strava.com/\">Strava</a></li>
  </ul>
  <p class=\"site-footer\">Rakesh Yuvaraj &middot; Climate change research</p>
</aside>")

(setq org-publish-project-alist
      `(("site-pages"
         :base-directory ,(expand-file-name "content/" my-site-root)
         :base-extension "org"
         :publishing-directory ,(expand-file-name "docs/" my-site-root)
         :recursive nil
         :publishing-function org-html-publish-to-html
         :section-numbers nil
         :with-toc nil
         :with-author nil
         :with-date nil
         :with-creator nil
         :html-doctype "html5"
         :html-html5-fancy t
         :html-head-include-default-style nil
         :html-head-include-scripts nil
         :html-validation-link nil
         :html-head "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><link rel=\"stylesheet\" href=\"assets/css/style.css\">"
         :html-preamble ,my-site-preamble
         :html-postamble ,my-site-postamble)

        ("site-static"
         :base-directory ,(expand-file-name "assets/" my-site-root)
         :base-extension "css\\|js\\|png\\|jpg\\|jpeg\\|gif\\|svg\\|webp\\|pdf"
         :publishing-directory ,(expand-file-name "docs/assets/" my-site-root)
         :recursive t
         :publishing-function org-publish-attachment)

        ("website" :components ("site-pages" "site-static"))))

(provide 'publish)
;;; publish.el ends here
