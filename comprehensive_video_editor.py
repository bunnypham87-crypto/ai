#!/usr/bin/env python3
"""
Comprehensive Video Editing Examples
Demonstrates various video editing capabilities using OpenCV and MoviePy
"""

import cv2
import numpy as np
from moviepy import VideoFileClip, ColorClip, CompositeVideoClip, concatenate_videoclips
import os

def create_test_videos():
    """Create multiple test videos for editing"""
    print("Creating test videos...")
    
    # Create different colored videos
    colors = [
        ((255, 0, 0), "red"),      # Red
        ((0, 255, 0), "green"),    # Green  
        ((0, 0, 255), "blue"),     # Blue
        ((255, 255, 0), "yellow")  # Yellow
    ]
    
    video_paths = []
    for color, name in colors:
        clip = ColorClip(size=(320, 240), color=color, duration=2)
        path = f"/workspace/{name}_video.mp4"
        clip.write_videofile(path, fps=24)
        video_paths.append(path)
        print(f"Created {name} video: {path}")
    
    return video_paths

def concatenate_videos(video_paths):
    """Concatenate multiple videos into one"""
    print("\nConcatenating videos...")
    
    clips = []
    for path in video_paths:
        clip = VideoFileClip(path)
        clips.append(clip)
    
    # Concatenate all clips
    final_clip = concatenate_videoclips(clips)
    
    output_path = "/workspace/concatenated_video.mp4"
    final_clip.write_videofile(output_path, fps=24)
    
    print(f"Concatenated video created: {output_path}")
    
    # Clean up
    for clip in clips:
        clip.close()
    final_clip.close()
    
    return output_path

def resize_video(video_path):
    """Resize a video to different dimensions"""
    print(f"\nResizing video: {video_path}")
    
    clip = VideoFileClip(video_path)
    
    # Resize to half size
    resized_clip = clip.resized(0.5)
    output_path = "/workspace/resized_video.mp4"
    resized_clip.write_videofile(output_path, fps=24)
    
    print(f"Resized video created: {output_path}")
    
    clip.close()
    resized_clip.close()
    
    return output_path

def extract_frames_opencv(video_path):
    """Extract frames using OpenCV"""
    print(f"\nExtracting frames from: {video_path}")
    
    cap = cv2.VideoCapture(video_path)
    frame_count = 0
    
    # Create frames directory
    frames_dir = "/workspace/frames"
    os.makedirs(frames_dir, exist_ok=True)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Save every 10th frame
        if frame_count % 10 == 0:
            frame_path = f"{frames_dir}/frame_{frame_count:04d}.jpg"
            cv2.imwrite(frame_path, frame)
        
        frame_count += 1
    
    cap.release()
    print(f"Extracted {frame_count} frames, saved every 10th frame to {frames_dir}")

def create_slideshow():
    """Create a slideshow from extracted frames"""
    print("\nCreating slideshow from frames...")
    
    frames_dir = "/workspace/frames"
    if not os.path.exists(frames_dir):
        print("No frames directory found, creating sample slideshow...")
        return
    
    # Get all frame files
    frame_files = [f for f in os.listdir(frames_dir) if f.endswith('.jpg')]
    frame_files.sort()
    
    if not frame_files:
        print("No frame files found")
        return
    
    # Create clips from frames
    clips = []
    for frame_file in frame_files[:5]:  # Use first 5 frames
        frame_path = os.path.join(frames_dir, frame_file)
        clip = VideoFileClip(frame_path).set_duration(1)  # 1 second per frame
        clips.append(clip)
    
    # Concatenate clips
    slideshow = concatenate_videoclips(clips)
    
    output_path = "/workspace/slideshow.mp4"
    slideshow.write_videofile(output_path, fps=24)
    
    print(f"Slideshow created: {output_path}")
    
    # Clean up
    for clip in clips:
        clip.close()
    slideshow.close()

def video_info(video_path):
    """Display detailed video information"""
    print(f"\nVideo Information for: {video_path}")
    
    # OpenCV info
    cap = cv2.VideoCapture(video_path)
    if cap.isOpened():
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(f"OpenCV Properties:")
        print(f"  Resolution: {width}x{height}")
        print(f"  FPS: {fps}")
        print(f"  Frame count: {frame_count}")
        print(f"  Duration: {frame_count/fps:.2f} seconds")
        print(f"  File size: {os.path.getsize(video_path)} bytes")
    
    cap.release()
    
    # MoviePy info
    try:
        clip = VideoFileClip(video_path)
        print(f"MoviePy Properties:")
        print(f"  Duration: {clip.duration:.2f} seconds")
        print(f"  Size: {clip.size}")
        print(f"  FPS: {clip.fps}")
        clip.close()
    except Exception as e:
        print(f"MoviePy error: {e}")

def main():
    """Main function demonstrating video editing capabilities"""
    print("=== Comprehensive Video Editing Demo ===")
    print("Environment: Linux with Python 3.13.3")
    print("Libraries: OpenCV 4.12.0, MoviePy 2.1.2")
    print()
    
    # Create test videos
    video_paths = create_test_videos()
    
    # Concatenate videos
    concatenated = concatenate_videos(video_paths)
    
    # Resize video
    resized = resize_video(concatenated)
    
    # Extract frames
    extract_frames_opencv(concatenated)
    
    # Create slideshow
    create_slideshow()
    
    # Show video information
    video_info(concatenated)
    video_info(resized)
    
    print("\n=== Video Editing Capabilities Summary ===")
    print("✓ Create videos from scratch")
    print("✓ Concatenate multiple videos")
    print("✓ Resize videos")
    print("✓ Extract frames from videos")
    print("✓ Create slideshows from images")
    print("✓ Read video properties and metadata")
    print("✓ Basic video processing with OpenCV")
    print("✓ Advanced video editing with MoviePy")
    
    print(f"\nGenerated files:")
    for file in os.listdir("/workspace"):
        if file.endswith(('.mp4', '.jpg')):
            size = os.path.getsize(f"/workspace/{file}")
            print(f"  {file} ({size} bytes)")

if __name__ == "__main__":
    main()