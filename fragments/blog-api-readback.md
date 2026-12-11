## Native media readback and complete collections

Use `ReadMedia` to inspect an existing attachment after an interrupted upload
without creating another one. Original-image verification resolves WordPress's
separate `original_image` name rather than treating a generated `-scaled` image
as the uploaded bytes. Collections use native `X-WP-TotalPages`, so exactly 100
or 200 records do not trigger an out-of-range request. Missing or invalid headers
hold the operation. See `Workflows/wordpress-blog-readback-and-pagination.md`.
