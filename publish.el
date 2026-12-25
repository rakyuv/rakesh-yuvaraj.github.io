;;; publish.el --- Build the personal website  -*- lexical-binding: t; -*-

;; Usage:
;;   1. Open this file and run M-x eval-buffer
;;   2. Run M-x org-publish RET website RET
;;      (use C-u M-x org-publish to force a full rebuild)

(require 'org)
(require 'ox-html)
(require 'ox-publish)

(defvar my-site-root
  (file-name-directory (or buffer-file-name load-file-name default-directory))
  "Root directory of the website repository.")

(defvar my-site-name "Your Name"
  "Name shown in the footer.")

(defvar my-site-nav
  '(("Home"     . "index.html")
    ("About"    . "about.html")
    ("Research" . "research.html")
    ("Writing"  . "writing.html")
    ("Sport"    . "sport.html"))
  "Links shown in the navigation bar of every page.")

(defun my-site-nav-html ()
  "Return the navigation bar as an HTML string."
  (concat "<nav>"
          (mapconcat (lambda (item)
                       (format "<a href=\"%s\">%s</a>" (cdr item) (car item)))
                     my-site-nav "\n")
          "</nav>"))

(defvar my-site-head
  (concat "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
          "<link rel=\"stylesheet\" href=\"assets/css/style.css\">")
  "Extra markup placed in the <head> of every page.")

(defvar my-site-footer
  (format "<p>&copy; %s &middot; <a href=\"https://github.com/yourusername\">GitHub</a></p>"
          my-site-name)
  "Footer markup placed at the bottom of every page.")

(setq org-publish-project-alist
      `(("site-pages"
         :base-directory ,(expand-file-name "content" my-site-root)
         :base-extension "org"
         :publishing-directory ,(expand-file-name "docs" my-site-root)
         :publishing-function org-html-publish-to-html
         :recursive nil
         :with-toc nil
         :with-author nil
         :with-creator nil
         :section-numbers nil
         :time-stamp-file nil
         :html-doctype "html5"
         :html-html5-fancy t
         :html-validation-link nil
         :html-head-include-default-style nil
         :html-head-include-scripts nil
         :html-head ,my-site-head
         :html-preamble ,(my-site-nav-html)
         :html-postamble ,my-site-footer)

        ("site-static"
         :base-directory ,(expand-file-name "assets" my-site-root)
         :base-extension "css\\|js\\|png\\|jpg\\|jpeg\\|gif\\|svg\\|webp\\|ico\\|pdf"
         :publishing-directory ,(expand-file-name "docs/assets" my-site-root)
         :recursive t
         :publishing-function org-publish-attachment)

        ("website"
         :components ("site-pages" "site-static"))))

(provide 'publish)
;;; publish.el ends here
