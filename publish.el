;;; publish.el --- Build the website into docs/  -*- lexical-binding: t; -*-

;; In Emacs:       M-x load-file RET publish.el RET, then M-x site-build RET
;; From a shell:   emacs --batch -l publish.el --eval '(site-build)'

(require 'ox-publish)
(require 'ox-html)

(defvar site-root
  (file-name-directory
   (or load-file-name buffer-file-name default-directory))
  "Absolute path of the repository.")

(defvar site-license-url "http://creativecommons.org/licenses/by-sa/4.0/")

(defvar site-nav
  '(("Home" . "/")
    ("Research" . "/research.html")
    ("Writing" . "/writing.html")
    ("Blog" . "/blog/")
    ("Sport" . "/sport.html")
    ("About" . "/about.html"))
  "Items shown in the top navigation bar.")

(defvar site-head
  "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
<link rel=\"stylesheet\" href=\"/static/style.css\">")

(defvar site-preamble
  (concat
   "<nav class=\"site-nav\">"
   (mapconcat (lambda (item)
                (format "<a href=\"%s\">%s</a>" (cdr item) (car item)))
              site-nav "")
   "</nav>"))

(defvar site-postamble
  (format "<p>Share under <a href=\"%s\">CC-BY-SA</a>.</p>" site-license-url))

(defvar site-html-props
  `(:publishing-function org-html-publish-to-html
    :base-extension "org"
    :recursive nil
    :section-numbers nil
    :with-toc nil
    :with-author nil
    :html-doctype "html5"
    :html-html5-fancy t
    :html-validation-link nil
    :html-head ,site-head
    :html-preamble ,site-preamble
    :html-postamble ,site-postamble)
  "Shared export settings for every HTML page.")

(setq org-publish-project-alist
      `(("pages"
         :base-directory ,(expand-file-name "content" site-root)
         :publishing-directory ,(expand-file-name "docs" site-root)
         ,@site-html-props)

        ("blog"
         :base-directory ,(expand-file-name "content/blog" site-root)
         :publishing-directory ,(expand-file-name "docs/blog" site-root)
         :auto-sitemap t
         :sitemap-filename "index.org"
         :sitemap-title "Blog"
         :sitemap-style list
         :sitemap-sort-files anti-chronologically
         :sitemap-file-entry-format "%d  *%t*"
         ,@site-html-props)

        ("static"
         :base-directory ,(expand-file-name "static" site-root)
         :base-extension "css\\|js\\|png\\|jpg\\|jpeg\\|gif\\|svg\\|pdf\\|woff2"
         :publishing-directory ,(expand-file-name "docs/static" site-root)
         :recursive t
         :publishing-function org-publish-attachment)

        ("site"
         :components ("pages" "blog" "static"))))

(defun site-build ()
  "Publish the whole site into docs/."
  (interactive)
  (let ((docs (expand-file-name "docs" site-root)))
    (make-directory docs t)
    (org-publish "site" t)
    ;; Tell GitHub Pages not to run Jekyll on the output.
    (with-temp-file (expand-file-name ".nojekyll" docs))
    (message "Site built in %s" docs)))

(provide 'publish)
;;; publish.el ends here
