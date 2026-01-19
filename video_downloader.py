import yt_dlp
import os

def download_video(url):
    try:
        print(f"\nSearching for video details: {url}...")

        ydl_opts = {
            'format': 'bestvideo+bestaudio',
            'merge_output_format': 'mp4',
            'outtmpl': 'Movies/%(title)s.%(ext)s',
            'quiet': False,
            'no_warnings': True,

        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            video_title = info.get('title', 'Unknown Video')

        print(f"\nSuccessfully Saved: {video_title}")

    except Exception as e:
        print(f"\nVideo download failed: {e}")


if __name__ == "__main__":
    print("YouTube Video Downloader")

    if not os.path.exists('Movies'):
        os.makedirs('Movies')

    while True:
        url = input("\nEnter YouTube url (q to quit): ").strip()

        if url.lower() == 'q':
            break

        if url:
            download_video(url)
