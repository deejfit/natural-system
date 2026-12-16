FROM nginx:alpine
COPY website/ /usr/share/nginx/html/
COPY docs/SPEC.md /usr/share/nginx/html/docs/SPEC.md
COPY docs/DECISIONS.md /usr/share/nginx/html/docs/DECISIONS.md
COPY docs/ASTRONOMY.md /usr/share/nginx/html/docs/ASTRONOMY.md
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY docker/40-umami.sh /docker/40-umami.sh
COPY docker/entrypoint.sh /entrypoint.sh
RUN chmod 755 /docker/40-umami.sh /entrypoint.sh
ENTRYPOINT ["/entrypoint.sh"]
CMD ["nginx", "-g", "daemon off;"]
EXPOSE 80
