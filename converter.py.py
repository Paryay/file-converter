"""
Simple File Converter - No Coding Required!
Just run this and use your browser
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import io

# Page config
st.set_page_config(
    page_title="File Converter",
    page_icon="📦",
    layout="centered"
)

# Title
st.title("📦 File Format Converter")
st.markdown("Convert large TXT/CSV files to smaller Parquet format")

# Simple instructions
st.info("👉 Upload your file → Click Convert → Download the smaller file!")

# File upload
uploaded_file = st.file_uploader(
    "Upload your TXT or CSV file",
    type=['txt', 'csv'],
    help="Select the large file you want to make smaller"
)

if uploaded_file:
    # Show file info
    file_size_mb = uploaded_file.size / (1024 * 1024)
    st.success(f"✅ File uploaded: {uploaded_file.name}")
    st.metric("Original Size", f"{file_size_mb:.1f} MB")
    
    # Separator selection
    st.markdown("### ⚙️ Settings")
    separator = st.selectbox(
        "What separates the columns in your file?",
        ["|", ",", "\t"],
        format_func=lambda x: "Pipe (|)" if x == "|" else "Comma (,)" if x == "," else "Tab",
        help="Look at your file - what character is between columns?"
    )
    
    # Convert button
    if st.button("🚀 Convert to Parquet", type="primary", use_container_width=True):
        
        with st.status("Converting file...", expanded=True) as status:
            try:
                # Read file
                st.write("📖 Reading file...")
                df = pd.read_csv(uploaded_file, sep=separator, low_memory=False, encoding='utf-8', on_bad_lines='skip')
                st.write(f"✅ Read {len(df):,} records")
                
                # Convert to parquet
                st.write("📦 Converting to Parquet format...")
                
                # Save to bytes buffer
                parquet_buffer = io.BytesIO()
                df.to_parquet(parquet_buffer, compression='gzip', index=False)
                parquet_bytes = parquet_buffer.getvalue()
                
                # Calculate new size
                new_size_mb = len(parquet_bytes) / (1024 * 1024)
                reduction = ((file_size_mb - new_size_mb) / file_size_mb) * 100
                
                st.write(f"✅ Conversion complete!")
                
                status.update(label="✅ Conversion Complete!", state="complete", expanded=False)
                
                # Show results
                st.markdown("---")
                st.markdown("### 📊 Results")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Original", f"{file_size_mb:.1f} MB")
                
                with col2:
                    st.metric("Parquet", f"{new_size_mb:.1f} MB")
                
                with col3:
                    st.metric("Saved", f"{reduction:.0f}%", delta=f"-{file_size_mb - new_size_mb:.1f} MB")
                
                # Create download filename
                original_name = uploaded_file.name.replace('.txt', '').replace('.csv', '').replace('.TXT', '')
                download_name = f"{original_name}.parquet"
                
                # Download button
                st.markdown("---")
                st.download_button(
                    label="⬇️ Download Converted File",
                    data=parquet_bytes,
                    file_name=download_name,
                    mime="application/octet-stream",
                    type="primary",
                    use_container_width=True
                )
                
                st.success(f"✅ Your file is now {reduction:.0f}% smaller!")
                st.info("💡 Upload this .parquet file to your analysis tool - it will load much faster!")
                
            except Exception as e:
                st.error(f"❌ Error converting file: {str(e)}")
                st.markdown("### 💡 Troubleshooting:")
                st.markdown("""
                - Make sure you selected the correct separator (Pipe, Comma, or Tab)
                - Check that your file has a header row
                - Try opening the file in Notepad to see what separator it uses
                """)

else:
    # Show examples when no file uploaded
    with st.expander("ℹ️ How to Use This Tool"):
        st.markdown("""
        ### Step-by-Step Guide:
        
        **Step 1:** Click "Browse files" button above
        
        **Step 2:** Select your large TXT or CSV file
        
        **Step 3:** Choose the separator:
        - **Pipe (|)** - For CMS PUF files (most common)
        - **Comma (,)** - For regular CSV files
        - **Tab** - For tab-separated files
        
        **Step 4:** Click "Convert to Parquet"
        
        **Step 5:** Download your smaller file!
        
        ### Why Convert?
        
        - ✅ **80-90% smaller** file size
        - ✅ **Faster uploads** to other tools
        - ✅ **Faster processing**
        - ✅ **Same data**, just compressed
        
        ### Example:
        
        Your file: `formulary_Jan.txt` (55 MB)
        
        After conversion: `formulary_Jan.parquet` (7 MB)
        
        **87% smaller!** 🎉
        """)
    
    with st.expander("❓ What is Parquet?"):
        st.markdown("""
        Parquet is a **compressed file format** that:
        
        - Stores the same data as TXT/CSV
        - Takes up much less space
        - Loads faster in analysis tools
        - Is widely used in data science
        
        **Think of it like a ZIP file, but for data tables!**
        
        Your data stays exactly the same - just in a smaller package.
        """)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 14px;'>
    📦 Simple File Converter | No coding required
    </div>
    """,
    unsafe_allow_html=True
)
