import keyboard  
import subprocess
import yt_dlp as youtube_dl
import sys
import time


def get_direct_video_url(video_url):
    ydl_opts = {
        'quiet': True,
        'extract_flat': True,
        'force_generic_extractor': True,
        'format': 'best',
    }

    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        if 'url' in info:
            return info['url']

def play_youtube_video(video_url, start_time=None, end_time=None):
    direct_url = get_direct_video_url(video_url)
    if direct_url:
        mpv_command = ["mpv", direct_url]
        if start_time:
            mpv_command.extend(["--start=" + start_time])  
        if end_time:
            mpv_command.extend(["--end=" + end_time])
            
        mpv_command.extend(["--geometry=640x480"])
        try:
            process = subprocess.Popen(mpv_command)

            marking_end_time = False

            while process.poll() is None:
                if keyboard.is_pressed('q'):
                    if not marking_end_time:
                        marking_end_time = True
                        print("Press 'q' again to mark the end time.")
                        time.sleep(1)  # Delay to avoid immediate key press detection
                    else:
                        end_time = time.strftime("%H:%M:%S", time.gmtime())
                        print(f"End time marked as: {end_time}")
                        marking_end_time = False

            process.terminate()

        except FileNotFoundError:
            print("Error: mpv player not found.")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print(f"No video URL for {video_url}")



        
def main():


    if len(sys.argv) < 2:
        print("Error: Missing file path argument.")
        print("Usage: python script.py <file_path>")
        return

    file_path = sys.argv[1]

    try:
        with open(file_path, 'r') as file:
            lines = [line.strip() for line in file if line.strip()]
        if not lines:
            print("No video URLs found in the file.")
            return
        for line in lines:
            parts = line.split(",")
            video_url = parts[0].strip()
            start_time = parts[1].strip() if len(parts) > 1 else None
            end_time = parts[2].strip() if len(parts) > 2 else None
            print(f"Playing video: {video_url}, Start: {start_time}, End: {end_time}")

            play_youtube_video(video_url, start_time, end_time)

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
