FROM nginx:alpine
COPY website/ /usr/share/nginx/html/
COPY docs/Reinventing-Time-EN.md /usr/share/nginx/html/docs/Reinventing-Time-EN.md
COPY docs/SPEC.md /usr/share/nginx/html/docs/SPEC.md
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
