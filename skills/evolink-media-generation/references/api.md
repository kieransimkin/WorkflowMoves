# EvoLink API reference for this skill

The live source of truth is EvoLink's official documentation, not this file.

- Documentation index: `https://evolink.ai/docs/llms.txt`
- Image generation: `POST https://api.evolink.ai/v1/images/generations`
- Video generation: `POST https://api.evolink.ai/v1/videos/generations`
- Task status: `GET https://api.evolink.ai/v1/tasks/{task_id}`
- Credits: `GET https://api.evolink.ai/v1/credits`
- Local image upload: `POST https://files-api.evolink.ai/api/v1/files/upload/stream`
- File quota: `GET https://files-api.evolink.ai/api/v1/files/quota`

EvoLink's documentation index links a separate OpenAPI JSON document for each image/video operation. The helper discovers those links live and extracts the actual `model` enum plus the corresponding request schema. This avoids freezing a model list that will become stale.

The documentation retrieved on 2026-09-05 described asynchronous image/video tasks, result lookup through `/v1/tasks/{task_id}`, generated-result URLs expiring after 24 hours, and uploaded reference images expiring after 72 hours. Recheck the live documentation whenever those details affect a decision.

## Commands

Run commands from the skill folder or use an absolute path to the script.

```powershell
python scripts/evolink_media.py doctor
python scripts/evolink_media.py configure
python scripts/evolink_media.py models --kind image --contains seedream
python scripts/evolink_media.py models --kind video --contains wan
python scripts/evolink_media.py schema wan3.0-text-to-video
python scripts/evolink_media.py validate --kind video --payload .\request.json
python scripts/evolink_media.py credits
python scripts/evolink_media.py file-quota
```

After the owner approves the exact external action:

```powershell
python scripts/evolink_media.py upload .\reference.png --confirm-external-upload --record-dir .\evolink-evidence
python scripts/evolink_media.py generate --kind video --payload .\request.json --output-dir .\evolink-generations --confirm-chargeable-request
python scripts/evolink_media.py status task-unified-EXAMPLE --record-dir .\evolink-generations\task-unified-EXAMPLE
python scripts/evolink_media.py download task-unified-EXAMPLE --output-dir .\evolink-generations\task-unified-EXAMPLE
python scripts/evolink_media.py first-frame .\final.mp4 --output-dir .\qa
```

`generate` refuses to submit without its chargeable-request guard. `upload` refuses to transmit a file without its external-upload guard. These flags record that approval was obtained; they are not substitutes for obtaining it.

## Payload shape

Use the chosen model's live schema. A minimal payload usually resembles:

```json
{
  "model": "MODEL_ID_FROM_LIVE_DISCOVERY",
  "prompt": "Exact reviewed prompt"
}
```

Do not assume shared fields across models. Aspect ratio may be `size` or `aspect_ratio`; image inputs may be `image_urls`, `image_start`, or another model-specific field; supported durations and qualities vary. `schema MODEL_ID` resolves those differences from the current official spec.
