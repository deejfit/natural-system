# Deploy on Coolify

The repository includes a static Nginx image and needs no application secrets. In Coolify, create a **Public Repository** application on the intended server using the following settings.

| Setting | Value |
|---|---|
| Repository | `https://github.com/deejfit/natural-system` |
| Branch | `main` |
| Build pack | Dockerfile |
| Base directory | `/` |
| Dockerfile location | `/Dockerfile` |
| Port | `80` |
| Domains | `https://naturalsystem.org,https://natuurlijkestelsel.nl` |
| Health check | HTTP `GET /healthz` on port 80 |

The English domain serves English at the root. The Dutch domain serves Dutch at the root. The same Dutch page is available at `/nl/`. Both serve the paper, the draft specification, the design decisions, and the site assets.

Point both domains to the Coolify server with the required DNS records. Only add an AAAA record if the server accepts the deployment over IPv6. Leave DNS and TLS service to Coolify’s proxy after verifying the records. The deployment should be started after the domains resolve to the intended server.

After deployment, check both roots, `/healthz`, `/paper/`, the Earth Local city picker, and the Moon and Season controls.

[Coolify Dockerfile documentation](https://coolify.io/docs/applications/builds/dockerfile)
