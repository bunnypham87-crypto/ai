#!/usr/bin/env python3
"""
Simple Video Editing Demo - Working Version
Demonstrates basic video editing capabilities
"""

import cv2
import numpy as np
from moviepy import VideoFileClip, ColorClip, concatenate_videoclips
import os

def create_basic_videos():
    """Create simple colored videos"""
    print("Creating basic test videos...")
    
    # Create a red video
    red_clip = ColorClip(size=(320, 240), color=(255, 0, 0), duration=2)
    red_path = "/workspace/red_test.mp4"
    red_clip.write_videofile(red_path, fps=24)
    print(f"Created: {red_path}")
    
    # Create a blue video  
    blue_clip = ColorClip(size=(320, 240), color=(0, 0, 255), duration=2)
    blue_path = "/workspace/blue_test.mp4"
    blue_clip.write_videofile(blue_path, fps=24)
    print(f"Created: {blue_path}")
    
    return red_path, blue_path

def concatenate_videos(video1_path, video2_path):
    """Concatenate two videos"""
    print(f"\nConcatenating {video1_path} and {video2_path}")
    
    clip1 = VideoFileClip(video1_path)
    clip2 = VideoFileClip(video2_path)
    
    # Concatenate
    final_clip = concatenate_videoclips([clip1, clip2])
    
    output_path = "/workspace/combined_video.mp4"
    final_clip.write_videofile(output_path, fps=24)
    print(f"Combined video created: {output_path}")
    
    # Clean up
    clip1.close()
    clip2.close()
    final_clip.close()
    
    return output_path

def analyze_video(video_path):
    """Analyze video properties using OpenCV"""
    print(f"\nAnalyzing video: {video_path}")
    
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Error: Could not open video")
        return
    
    # Get properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    print(f"Video Properties:")
    print(f"  Resolution: {width}x{height}")
    print(f"  FPS: {fps}")
    print(f"  Frame count: {frame_count}")
    print(f"  Duration: {frame_count/fps:.2f} seconds")
    print(f"  File size: {os.path.getsize(video_path)} bytes")
    
    # Extract first frame
    ret, frame = cap.read()
    if ret:
        frame_path = "/workspace/first_frame.jpg"
        cv2.imwrite(frame_path, frame)
        print(f"First frame saved: {frame_path}")
    
    cap.release()

def create_frame_sequence():
    """Create a sequence of frames and make a video"""
    print("\nCreating frame sequence...")
    
    # Create frames directory
    frames_dir = "/workspace/frame_sequence"
    os.makedirs(frames_dir, exist_ok=True)
    
    # Create 10 frames with different colors
    for i in range(10):
        # Create a colored frame
        frame = np.zeros((240, 320, 3), dtype=np.uint8)
        
        # Gradient color based on frame number
        color_value = int(255 * i / 9)
        frame[:, :] = [color_value, 128, 255 - color_value]
        
        # Add frame number text
        cv2.putText(frame, f"Frame {i}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Save frame
        frame_path = f"{frames_dir}/frame_{i:03d}.jpg"
        cv2.imwrite(frame_path, frame)
    
    print(f"Created 10 frames in {frames_dir}")
    
    # Create video from frames using OpenCV
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter('/workspace/frame_sequence_video.mp4', fourcc, 5.0, (320, 240))
    
    for i in range(10):
        frame_path = f"{frames_dir}/frame_{i:03d}.jpg"
        frame = cv2.imread(frame_path)
        out.write(frame)
    
    out.release()
    print("Created video from frame sequence: /workspace/frame_sequence_video.mp4")

def main():
    """Main demo function"""
    print("=== Simple Video Editing Demo ===")
    print("Environment: Linux with Python 3.13.3")
    print("Libraries: OpenCV 4.12.0, MoviePy 2.1.2")
    print()
    
    # Create basic videos
    red_path, blue_path = create_basic_videos()
    
    # Concatenate videos
    combined_path = concatenate_videos(red_path, blue_path)
    
    # Analyze videos
    analyze_video(red_path)
    analyze_video(combined_path)
    
    # Create frame sequence
    create_frame_sequence()
    
    print("\n=== Summary ===")
    print("✓ Video creation from scratch")
    print("✓ Video concatenation")
    print("✓ Video analysis and property extraction")
    print("✓ Frame extraction and saving")
    print("✓ Creating videos from frame sequences")
    print("✓ Basic video processing with OpenCV")
    print("✓ Advanced video editing with MoviePy")
    
    print(f"\nGenerated files:")
    for file in sorted(os.listdir("/workspace")):
        if file.endswith(('.mp4', '.jpg')):
            size = os.path.getsize(f"/workspace/{file}")
            print(f"  {file} ({size} bytes)")

if __name__ == "__main__":
    main()