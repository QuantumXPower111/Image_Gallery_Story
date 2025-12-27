import streamlit as st
import os
import re
from PIL import Image  # For image validation

# Custom CSS for gallery styling (responsive grid layout)
st.markdown("""
    <style>
    .gallery {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
        gap: 20px;
        padding: 20px;
    }
    .gallery-item {
        border: 1px solid #ddd;
        border-radius: 8px;
        padding: 10px;
        background-color: #f9f9f9;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .gallery-item img {
        width: 100%;
        height: auto;
        border-radius: 8px;
    }
    .pagination {
        display: flex;
        justify-content: center;
        margin: 20px 0;
    }
    .pagination button {
        margin: 0 10px;
    }
    .stProgress > div > div > div > div {
        background-color: #ff4b4b;
    }
    </style>
""", unsafe_allow_html=True)

# Function to extract stories from text file - CACHED VERSION
@st.cache_data  # Cache for performance
def extract_stories_cached(txt_path):
    """Extract stories from a formatted text file"""
    if not os.path.exists(txt_path):
        return []
    
    stories = []
    try:
        with open(txt_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
            # Try multiple formats
            # Format 1: === Title ===
            story_pattern = r'=== (.+?) ===\n(.*?)(?=\n=== |\Z)'
            matches = re.findall(story_pattern, content, re.DOTALL)
            
            for title, text in matches:
                text = text.strip()
                text = re.sub(r'\n\s*\n', '\n\n', text)
                stories.append({'title': title.strip(), 'text': text})
            
            # Format 2: # Title
            if not stories:
                story_pattern = r'# (.+?)\n(.*?)(?=\n# |\Z)'
                matches = re.findall(story_pattern, content, re.DOTALL)
                
                for title, text in matches:
                    text = text.strip()
                    text = re.sub(r'\n\s*\n', '\n\n', text)
                    stories.append({'title': title.strip(), 'text': text})
            
            # Format 3: Title: (colon separated)
            if not stories:
                story_pattern = r'(.+?):\n(.*?)(?=\n.+?: |\Z)'
                matches = re.findall(story_pattern, content, re.DOTALL)
                
                for title, text in matches:
                    text = text.strip()
                    text = re.sub(r'\n\s*\n', '\n\n', text)
                    stories.append({'title': title.strip(), 'text': text})
            
            # Format 4: Simple line-by-line (title on one line, content after)
            if not stories:
                lines = content.strip().split('\n')
                current_title = None
                current_content = []
                
                for line in lines:
                    line = line.strip()
                    if line and not current_title:
                        # First non-empty line is a title
                        current_title = line
                    elif line and current_title:
                        # Content lines
                        current_content.append(line)
                    elif not line and current_title and current_content:
                        # Empty line signals end of story
                        stories.append({
                            'title': current_title,
                            'text': '\n'.join(current_content)
                        })
                        current_title = None
                        current_content = []
                
                # Don't forget the last story
                if current_title and current_content:
                    stories.append({
                        'title': current_title,
                        'text': '\n'.join(current_content)
                    })
        
        # If still no stories, create generic stories
        if not stories:
            generic_stories = [
                {
                    'title': 'The Enchanted Forest',
                    'text': 'Once upon a time, in a magical forest filled with glowing mushrooms and talking animals, a young adventurer discovered a hidden path that led to a secret garden where time stood still and flowers bloomed in impossible colors.'
                },
                {
                    'title': 'Midnight in Paris',
                    'text': 'Under the shimmering lights of the Eiffel Tower, two strangers met by chance at a quaint bookstore. Their shared love for rare manuscripts led them on a nocturnal adventure through the hidden passages of the City of Light.'
                },
                {
                    'title': 'Ocean\'s Whisper',
                    'text': 'A marine biologist studying bioluminescent plankton in the deep sea discovers a previously unknown species that communicates through light patterns, revealing secrets of ocean currents and ancient marine civilizations.'
                },
                {
                    'title': 'The Clockmaker\'s Secret',
                    'text': 'In a small Swiss village, an elderly clockmaker reveals to his apprentice that each of his intricate timepieces contains a tiny window into different moments of history, allowing glimpses into the past and future.'
                },
                {
                    'title': 'Desert Mirage',
                    'text': 'Lost in the Sahara, an archaeologist stumbles upon an oasis that appears only under specific constellations. Within its waters, reflections show not the present sky, but star patterns from thousands of years ago.'
                },
                {
                    'title': 'Library of Echoes',
                    'text': 'A librarian discovers that certain rare books in her collection absorb the emotions and memories of their readers, creating living stories that change with each new person who turns their pages.'
                }
            ]
            stories = generic_stories
        
    except Exception as e:
        st.error(f"Error reading stories from text file: {e}")
        # Fallback to generic stories
        stories = [
            {
                'title': 'Sample Story 1',
                'text': 'This is a sample story text. Replace with your own stories in the image_story.txt file.'
            },
            {
                'title': 'Sample Story 2', 
                'text': 'Another sample story. Create your stories in the proper format in the text file.'
            }
        ]
    
    return stories

# Function to load images from folder with metadata - CACHED VERSION
@st.cache_data
def load_images_with_metadata(image_folder):
    """Load images with additional metadata (file size, dimensions, etc.)"""
    if not os.path.exists(image_folder):
        st.error(f"⚠️ Images folder does not exist: {os.path.abspath(image_folder)}")
        return []
    
    images_metadata = []
    supported_formats = ('.jpg', '.png', '.jpeg', '.gif', '.bmp', '.webp')
    
    # List all files in directory
    try:
        files = os.listdir(image_folder)
    except Exception as e:
        st.error(f"❌ Cannot read images folder: {e}")
        return []
    
    if not files:
        st.warning("📂 Images folder is empty")
        return []
    
    # Sort files for consistent ordering
    files = sorted(files)
    
    for file in files:
        if file.lower().endswith(supported_formats):
            img_path = os.path.join(image_folder, file)
            try:
                # Try to open and validate the image
                img = Image.open(img_path)
                img.verify()  # Verify it's a valid image
                
                # Get image metadata
                img_info = {
                    'path': img_path,
                    'filename': file,
                    'name': os.path.splitext(file)[0],  # Name without extension
                    'size': os.path.getsize(img_path),
                    'format': file.split('.')[-1].upper(),
                    'dimensions': img.size,
                    'created_time': os.path.getctime(img_path),
                    'modified_time': os.path.getmtime(img_path)
                }
                
                images_metadata.append(img_info)
                
            except Exception as e:
                st.warning(f"⚠️ Skipping invalid image {file}: {e}")
    
    return images_metadata

# Main app
def main():
    st.title('Image Gallery with Stories')
    st.write('Browse images paired with stories from a text file.')
    
    # File paths - using relative paths
    story_file = 'image_story.txt'
    image_folder = 'images'
    
    # Initialize session state
    if 'stories' not in st.session_state:
        st.session_state.stories = []
    if 'images_metadata' not in st.session_state:
        st.session_state.images_metadata = []
    if 'page' not in st.session_state:
        st.session_state.page = 0
    if 'pairing_method' not in st.session_state:
        st.session_state.pairing_method = 'sequential'
    
    # Sidebar configuration
    with st.sidebar:
        st.header("Configuration")
        
        pairing_method = st.selectbox(
            "Pairing Method",
            ["sequential", "random", "by_name"],
            index=["sequential", "random", "by_name"].index(st.session_state.pairing_method)
        )
        
        if pairing_method != st.session_state.pairing_method:
            st.session_state.pairing_method = pairing_method
            st.rerun()
        
        items_per_page = st.slider("Items per page", 1, 12, 6)
        
        sort_by = st.selectbox(
            "Sort images by",
            ["filename", "size", "created_time", "modified_time", "random"]
        )
        
        # File existence check
        st.header("File Status")
        if os.path.exists(story_file):
            st.success("✅ Story file found")
        else:
            st.warning("⚠️ Story file not found")
            st.info("Create 'image_story.txt' with your stories")
            
        if os.path.exists(image_folder):
            st.success("✅ Images folder found")
        else:
            st.warning("⚠️ Images folder not found")
            st.info("Create 'images' folder with your images")
    
    # Load stories
    if not st.session_state.stories:
        with st.spinner("Loading stories..."):
            stories = extract_stories_cached(story_file)
            st.session_state.stories = stories
        if stories:
            st.success(f"✅ Loaded {len(stories)} stories")
    
    # Load images
    if not st.session_state.images_metadata:
        with st.spinner("Loading images..."):
            images_metadata = load_images_with_metadata(image_folder)
            st.session_state.images_metadata = images_metadata
        if images_metadata:
            st.success(f"✅ Loaded {len(images_metadata)} images")
        else:
            st.warning("No images loaded. Please check the images folder.")
    
    # Get data from session state
    stories = st.session_state.stories
    images_metadata = st.session_state.images_metadata
    
    if not stories:
        st.error("No stories available. Please create an 'image_story.txt' file.")
        return
        
    if not images_metadata:
        st.error("No images available. Please add images to the 'images' folder.")
        return
    
    # Apply sorting
    if sort_by == "size":
        images_metadata.sort(key=lambda x: x['size'])
    elif sort_by == "created_time":
        images_metadata.sort(key=lambda x: x['created_time'])
    elif sort_by == "modified_time":
        images_metadata.sort(key=lambda x: x['modified_time'])
    elif sort_by == "random":
        import random
        random.shuffle(images_metadata)
    else:  # filename
        images_metadata.sort(key=lambda x: x['filename'])
    
    # Summary
    with st.expander("📊 Summary", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Stories", len(stories))
        with col2:
            st.metric("Total Images", len(images_metadata))
        with col3:
            total_pages = max(1, (len(images_metadata) + items_per_page - 1) // items_per_page)
            st.metric("Total Pages", total_pages)
    
    # Pagination
    total_pages = max(1, (len(images_metadata) + items_per_page - 1) // items_per_page)
    
    # Pagination controls
    st.markdown('<div class="pagination">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns([1, 1, 2, 1])
    with col1:
        if st.button('◀', disabled=(st.session_state.page == 0)):
            st.session_state.page -= 1
            st.rerun()
    with col2:
        if st.button('▶', disabled=(st.session_state.page >= total_pages - 1)):
            st.session_state.page += 1
            st.rerun()
    with col3:
        page_display = st.empty()
        page_display.markdown(f"<div style='text-align: center;'><h4>Page {st.session_state.page + 1} of {total_pages}</h4></div>", unsafe_allow_html=True)
    with col4:
        if st.button('Reset'):
            st.session_state.page = 0
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Display gallery for current page
    start_idx = st.session_state.page * items_per_page
    end_idx = min(start_idx + items_per_page, len(images_metadata))
    page_images = images_metadata[start_idx:end_idx]
    
    if not page_images:
        st.warning("No images to display on this page.")
        return
    
    # Gallery display
    st.markdown('<div class="gallery">', unsafe_allow_html=True)
    
    for idx, img_info in enumerate(page_images):
        # Determine which story to pair with this image
        if pairing_method == "sequential":
            story_idx = (start_idx + idx) % len(stories)
            story = stories[story_idx]
        elif pairing_method == "random":
            import random
            story_idx = random.randint(0, len(stories) - 1)
            story = stories[story_idx]
        elif pairing_method == "by_name":
            # Try to match image name with story title
            img_name_lower = img_info['name'].lower()
            matched_story = None
            for s in stories:
                if s['title'].lower() in img_name_lower or img_name_lower in s['title'].lower():
                    matched_story = s
                    break
            story = matched_story if matched_story else stories[idx % len(stories)]
        else:
            story = stories[idx % len(stories)]
        
        st.markdown('<div class="gallery-item">', unsafe_allow_html=True)
        
        # Display image
        try:
            img = Image.open(img_info['path'])
            st.image(img, caption=f"{img_info['filename']}")
        except Exception as e:
            st.error(f"Failed to load image: {img_info['filename']}")
            st.error(f"Error: {e}")
        
        # Display story title
        st.subheader(story['title'])
        
        # Image info
        with st.expander("📷 Image Details"):
            col_info1, col_info2 = st.columns(2)
            with col_info1:
                st.write(f"**File:** {img_info['filename']}")
                st.write(f"**Format:** {img_info['format']}")
                if img_info['dimensions']:
                    st.write(f"**Size:** {img_info['dimensions'][0]} × {img_info['dimensions'][1]}")
            with col_info2:
                st.write(f"**File Size:** {img_info['size'] / 1024:.1f} KB")
                st.write(f"**Pairing:** {pairing_method}")
        
        # Removed: Story content expander
        # with st.expander("📖 Read Story"):
        #     st.markdown(f'<div class="story-text">{story["text"]}</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Bottom controls
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button('🔄 Reload All Data'):
            st.session_state.stories = []
            st.session_state.images_metadata = []
            st.session_state.page = 0
            st.rerun()
    with col2:
        if st.button('📋 Copy Pairings'):
            # Create a simple text representation of pairings
            pairings_text = "Image-Story Pairings:\n\n"
            for idx, img_info in enumerate(images_metadata):
                if pairing_method == "sequential":
                    story_idx = idx % len(stories)
                    story_title = stories[story_idx]['title']
                elif pairing_method == "random":
                    story_title = "Randomly Assigned"
                elif pairing_method == "by_name":
                    story_title = "Name-based Assignment"
                else:
                    story_title = "Unknown"
                
                pairings_text += f"{img_info['filename']} → {story_title}\n"
            
            st.code(pairings_text, language='text')

if __name__ == '__main__':
    main()
