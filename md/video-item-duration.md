I see the issue - the `video-item-duration` is currently just displaying the static text "Video" instead of the actual duration of each video. Let me fix this by implementing real video duration display:

## Current Problem:

The duration is hardcoded as "Video" for all videos:
```html
<div class="video-item-duration">Video</div>
```

## Solution: Add Real Video Duration Calculation

I'll update the JavaScript to calculate and display the actual duration for each video:

```javascript
// After loading videos
window.onload = function() {
    // Get all videos
    const videoItems = document.querySelectorAll('.video-item');
    videos = Array.from(videoItems).map(item => item.dataset.video);
    
    if (videos.length > 0) {
        playVideo(videos[0]);
        // Calculate and display durations for all videos
        calculateVideoDurations();
    }
};

// Calculate video durations
function calculateVideoDurations() {
    videos.forEach((videoName, index) => {
        const video = document.createElement('video');
        video.src = `/video/${encodeURIComponent(videoName)}`;
        
        video.addEventListener('loadedmetadata', function() {
            const duration = formatDuration(video.duration);
            const durationElements = document.querySelectorAll('.video-item-duration');
            if (durationElements[index]) {
                durationElements[index].textContent = duration;
            }
        });
    });
}

// Format duration to MM:SS
function formatDuration(seconds) {
    const mins = Math.floor(seconds / 60);
    const secs = Math.floor(seconds % 60);
    return `${mins}:${secs.toString().padStart(2, '0')}`;
}
```

## Implementation Steps:

1. **Add the duration calculation functions** to the JavaScript section
2. **Call the calculation** after loading videos
3. **Update the HTML** to handle the dynamic duration

## How It Works:

- Creates temporary video elements to load metadata
- Extracts duration when metadata is loaded
- Formats duration to MM:SS format
- Updates the duration text for each video item

This will replace the static "Video" text with actual video durations like "2:45" or "0:30", making the video list more informative.

Would you like me to implement this fix?