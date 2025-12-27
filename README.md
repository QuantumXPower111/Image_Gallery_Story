# Image Gallery with Stories

A Streamlit application that displays an interactive gallery of images paired with stories. The stories are loaded from a text file (`image_story.txt`), and images are pulled from an `images` folder. The app supports various pairing methods (sequential, random, by_name), pagination, sorting, and configuration options via a sidebar.

The stories can be sourced from the provided PDF "dastanhayeerotici-engelesi.pdf", which contains a collection of erotic stories. The app has been optimized for Windows 11 Pro and Visual Studio, with virtual environment setup and requirements included.

## Features

- **Responsive Grid Layout**: Images and stories displayed in a grid using custom CSS.
- **Pagination**: Navigate through pages with buttons (Previous, Next, Reset).
- **Pairing Methods**: Pair images with stories sequentially, randomly, or by name matching.
- **Sorting Options**: Sort images by filename, size, created time, modified time, or randomly.
- **Sidebar Configuration**: Select pairing method, items per page, and sort options.
- **File Status Check**: Displays if story file and images folder exist.
- **Summary Metrics**: Shows total stories, images, and pages.
- **Caching**: Uses `@st.cache_data` for efficient loading of stories and images.
- **Metadata**: Displays image details like file size, format, dimensions.
- **Reload and Copy**: Buttons to reload data or copy image-story pairings.
- **Fallback Stories**: Generic stories provided if text file is invalid or missing.
- **Error Handling**: Graceful handling for invalid images or files.

## Installation

1. Clone the repository:
   ```
   git clone <repo-url>
   cd <repo-dir>
   ```

2. Create and activate virtual environment (optimized for Windows 11 Pro):
   ```
   python -m venv venv
   venv\Scripts\activate.bat  # For Command Prompt
   # or venv\Scripts\Activate.ps1 for PowerShell
   ```

3. Install requirements (save as `requirements.txt`):
   ```
   # requirements.txt
   # Web app framework
   streamlit==1.29.0
   
   # Image handling
   pillow==10.1.0
   ```
   ```
   pip install -r requirements.txt
   ```

4. Prepare files:
   - Create an `images` folder in the root and add your images (JPG, PNG, etc.).
   - Create `image_story.txt` with stories in one of the supported formats (e.g., === Title === followed by text, or # Title, etc.).

5. Run the app:
   ```
   streamlit run app.py
   ```

In Visual Studio, set the Python interpreter to the virtual env and run from the terminal or debugger.

## Usage

- Open the app in your browser (localhost:8501).
- Use the sidebar to configure pairing, items per page, and sorting.
- Browse the gallery, view image details in expanders.
- Note: The story content expander is commented in the code; uncomment if needed.
- For stories from PDF, extract text and format into `image_story.txt`.

## Example Screenshot




## Story Source Analysis

The PDF "dastanhayeerotici-engelesi.pdf" contains 63 stories: 16 general erotic stories and 47 incest-themed stories.

### Story Distribution

### Top 5 Longest Stories (by Approximate Page Count)

## Contributing

Fork the repo, make changes, and submit a pull request. Ensure code is optimized for Windows and follows the safety instructions.

## License

MIT License. See LICENSE file for details.
