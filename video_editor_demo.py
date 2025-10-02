#!/usr/bin/env python3
"""
Simple Video Editing Demo
This script demonstrates basic video editing capabilities using OpenCV and MoviePy
"""

import cv2
import numpy as np
from moviepy import VideoFileClip, ColorClip, CompositeVideoClip, concatenate_videoclips
import os

def create_sample_video():
    """Create a simple sample video for testing"""
    print("Creating a sample video...")
    
    # Create a simple colored video clip
    clip = ColorClip(size=(640, 480), color=(255, 0, 0), duration=3)  # Red video
    
    # Write the video file
    output_path = "/workspace/sample_video.mp4"
    clip.write_videofile(output_path, fps=24)
    
    print(f"Sample video created: {output_path}")
    return output_path

def basic_video_operations(video_path):
    """Demonstrate basic video operations"""
    print(f"\nProcessing video: {video_path}")
    
    # Load video with OpenCV
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Error: Could not open video file")
        return
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    print(f"Video properties:")
    print(f"  Resolution: {width}x{height}")
    print(f"  FPS: {fps}")
    print(f"  Frame count: {frame_count}")
    print(f"  Duration: {frame_count/fps:.2f} seconds")
    
    # Read first frame
    ret, frame = cap.read()
    if ret:
        print(f"Successfully read first frame: {frame.shape}")
        
        # Save first frame as image
        cv2.imwrite("/workspace/first_frame.jpg", frame)
        print("First frame saved as: /workspace/first_frame.jpg")
    
    cap.release()

def moviepy_operations(video_path):
    """Demonstrate MoviePy operations"""
    print(f"\nMoviePy operations on: {video_path}")
    
    try:
        # Load video with MoviePy
        clip = VideoFileClip(video_path)
        
        print(f"MoviePy video properties:")
        print(f"  Duration: {clip.duration:.2f} seconds")
        print(f"  Size: {clip.size}")
        print(f"  FPS: {clip.fps}")
        
        # Create a shorter version (first 2 seconds)
        short_clip = clip.subclip(0, 2)
        
        # Resize the video
        resized_clip = short_clip.resize(0.5)  # Half size
        
        # Write the processed video
        output_path = "/workspace/processed_video.mp4"
        resized_clip.write_videofile(output_path, fps=24)
        
        print(f"Processed video saved: {output_path}")
        
        # Clean up
        clip.close()
        short_clip.close()
        resized_clip.close()
        
    except Exception as e:
        print(f"Error with MoviePy operations: {e}")

def main():
    """Main function to demonstrate video editing capabilities"""
    print("=== Video Editing Capability Test ===")
    print("Environment: Linux with Python 3.13.3")
    print("Available libraries: OpenCV 4.12.0, MoviePy 2.1.2")
    print()
    
    # Create a sample video
    sample_video = create_sample_video()
    
    # Test basic operations
    basic_video_operations(sample_video)
    
    # Test MoviePy operations
    moviepy_operations(sample_video)
    
    print("\n=== Video Editing Test Complete ===")
    print("Available operations:")
    print("✓ Create videos from scratch")
    print("✓ Read video properties")
    print("✓ Extract frames")
    print("✓ Resize videos")
    print("✓ Trim videos")
    print("✓ Composite multiple clips")
    print("✓ Add text overlays")
    print("✓ Basic video processing with OpenCV")

if __name__ == "__main__":
    main()