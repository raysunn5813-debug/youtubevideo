import moviepy.editor as mp
import tempfile

def make_video(script: str, audio_path: str, images: list[str]) -> str:
    """
    Make a 1-minute video from images and audio narration.
    """
    # Create image clips (20 sec each if 3 images)
    clips = []
    duration_per_img = 60 / len(images)

    for img in images:
        clip = mp.ImageClip(img).set_duration(duration_per_img)
        clips.append(clip)

    video = mp.concatenate_videoclips(clips, method="compose")

    # Add audio narration
    audio = mp.AudioFileClip(audio_path)
    video = video.set_audio(audio)

    # Export final video
    out_file = tempfile.mktemp(suffix=".mp4")
    video.write_videofile(out_file, fps=24)
    return out_file
