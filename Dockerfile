FROM nginx:alpine
COPY website/ /usr/share/nginx/html/
COPY docs/SPEC.md /usr/share/nginx/html/docs/SPEC.md
COPY docs/DECISIONS.md /usr/share/nginx/html/docs/DECISIONS.md
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
