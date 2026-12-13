# Deploy on Coolify

The repository includes a static Nginx image. The site serves with no required secrets. Page analytics load only when the Umami website id is present in the container environment. In Coolify, create a **Public Repository** application on the intended server using the following settings.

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

## Analytics

Both domains use [Umami](https://umami.is/) at `https://analytics.risingstep.com`. On startup, `docker/40-umami.sh` writes `/assets/analytics-config.js` from the container environment. Each HTML page loads that file, then `/assets/analytics.js`. The loader adds the Umami tracker only when the website id is a UUID. With no id, the site still serves and does not call the collector. English, Dutch, and the paper share one website id.

| Variable | Required | Value |
|---|---|---|
| `UMAMI_WEBSITE_ID` | To enable analytics | Website UUID from the Rising Step Umami instance. It is not in this repository. |
| `UMAMI_SCRIPT_SRC` | No | Tracker URL. When unset or empty, the image uses `https://analytics.risingstep.com/script.js`. |

Set these as Coolify environment variables for the application. Locally, put the same names in a gitignored `.env` at the repository root and pass it with `docker run --env-file .env`. Do not commit `.env`. The Python static server does not read `.env`; it serves the committed config, which leaves the tracker off.

`UMAMI_WEBSITE_ID` still has to be copied from the Natural System website in Umami. Restart the container after setting it. In that Umami website, allow `naturalsystem.org` and `natuurlijkestelsel.nl` if the domain list is restricted.

[Coolify Dockerfile documentation](https://coolify.io/docs/applications/builds/dockerfile)
