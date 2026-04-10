# Button Visibility Fix ✅

## Problem
The time range selector buttons (1M, 3M, 6M, 1Y, All) on the sales charts were not visible against the dark background.

## Solution
Updated the Plotly chart range selector styling to have proper contrast:

### Changes Made

#### app_premium.py (Dark Theme)
- **Background Color**: Changed from `white` to `#333333` (dark gray)
- **Font Color**: Added `#FFFFFF` (white) for text
- **Active Color**: `#667eea` (purple gradient)
- **Border**: Added `#666666` border with 1px width

#### app.py (Light Theme)
- **Background Color**: Changed from `lightgray` to `#E8E8E8` (lighter gray)
- **Font Color**: Added `#000000` (black) for text
- **Active Color**: Changed from `orange` to `#FF6B35` (vibrant orange)
- **Border**: Added `#999999` border with 1px width

### Button Styling Details

```python
rangeselector=dict(
    buttons=list([...]),
    bgcolor="#333333",           # Dark background for premium app
    activecolor="#667eea",       # Purple when selected
    font=dict(color="#FFFFFF"),  # White text
    bordercolor="#666666",       # Border for definition
    borderwidth=1
)
```

## Result
✅ All time range buttons (1M, 3M, 6M, 1Y, All) are now clearly visible
✅ Active button has distinct color highlighting
✅ Buttons have proper borders for better definition
✅ Text is readable on both light and dark themes

## Testing
Run the app and check the Historical Sales Data chart:
```bash
streamlit run app_premium.py
```

The buttons should now be clearly visible with white text on dark gray background!
