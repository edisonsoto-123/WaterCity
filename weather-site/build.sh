#!/usr/bin/env bash
# Construcción del sitio web con Emacs

emacs --batch \
  --load ./build-site.el \
  --eval "(org-publish-all t)"
