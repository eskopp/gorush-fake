# gorush-fake

> [!IMPORTANT]
> This project is still in active use but no longer developed. The repository is archived.

A tiny stand-in for [GoRush](https://github.com/appleboy/gorush) for local development.
It accepts the same requests, prints every push to the log and sends nothing to Firebase.
Use it to check that a `POST /api/push` arrives, not to test real delivery.

## Run

```
docker run --rm -p 127.0.0.1:8088:8088 ghcr.io/eskopp/gorush-fake
```

Try it:

```
curl -X POST http://127.0.0.1:8088/api/push \
  -H "Content-Type: application/json" \
  -d '{"notifications":[{"topic":"project_17_de","platform":2,"title":"Title","message":"Text"}]}'
```

The container prints the received body. The response is `{"counts":1,"logs":[],"success":"ok"}`.

## Endpoints

| Method | Path        | Result                                                              |
| ------ | ----------- | ------------------------------------------------------------------- |
| POST   | `/api/push` | `200` with the counts if `notifications` is a non-empty list, else `400` |
| GET    | `/healthz`  | `200`                                                               |

## Settings

| Variable | Default   | Meaning                                              |
| -------- | --------- | ---------------------------------------------------- |
| `HOST`   | `0.0.0.0` | Bind address. Use `127.0.0.1` with host networking.  |
| `PORT`   | `8088`    | Port, the same as GoRush.                            |

The fake has no authentication and does not check Firebase. Keep it on localhost.
