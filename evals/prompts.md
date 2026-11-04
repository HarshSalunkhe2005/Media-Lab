# Eval arm prompts (Phase 0)

Both arms: Sonnet subagent, one agent per brief per arm, same brief text, real rendered files, free local tools
(Python 3.13 with Pillow + edge-tts, ffmpeg). Video arms also save 3 frames (1 s, middle, last second) to `frames/`.
The installed plugin cache was 0.3.0, so the skill arm reads the repo's current skill folder (v1.1.1) directly.

## Plain arm (evals/runs/plain/<id>/)
"You are a content designer and developer. Do not use or read any skill named media-lab, anything under
~/.claude/plugins, or anything under C:\Users\Harsh\Projects\Media-Lab except writing your output folder (and reading the
fixture for brief 08). Do not fetch the Media Lab website. Tools: Python (Pillow, edge-tts), ffmpeg; no paid APIs; images
must be made locally or be CC0. Make it the way you normally would and check it however you normally would."
+ brief + output rules.

## Skill arm (evals/runs/skill/<id>/)
"The media-lab skill applies to this task. Its folder is C:\Users\Harsh\Projects\Media-Lab\plugins\media-lab\skills\media-lab.
Read SKILL.md first and follow it, loading its references only when it says; you may use its scripts and the medialab CLI
(python <skill>/scripts/medialab). Do not read the repo's evals/, src/, patterns/ or public/ folders."
+ the same brief + output rules.
