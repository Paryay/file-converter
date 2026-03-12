# 📦 File Format Converter

Simple web app to convert large TXT/CSV files to compressed Parquet format.

## 🚀 Live Demo
[Try it here!](YOUR_STREAMLIT_URL_HERE)

## ✨ Features
- ✅ Convert TXT/CSV to Parquet format
- ✅ Reduce file size by 80-90%
- ✅ No coding required - simple point-and-click
- ✅ Instant download of converted files
- ✅ Works with CMS PUF files and other large datasets

## 🎯 How to Use

1. **Upload** your TXT or CSV file
2. **Select** separator (Pipe `|`, Comma `,`, or Tab)
3. **Click** "Convert to Parquet"
4. **Download** the smaller file!

## 💼 Use Cases

Perfect for:
- 📊 CMS PUF files (formulary, pharmacy network, etc.)
- 📈 Large data files that exceed upload limits
- ⚡ Faster file processing and uploads
- 💾 Reducing storage costs

## 📊 Example

**Before:**
- File: `formulary_jan.txt` 
- Size: 55 MB

**After:**
- File: `formulary_jan.parquet`
- Size: 7 MB
- **Reduction: 87%!** 🎉

## 🛠️ Technical Details

- **Built with:** Streamlit, Pandas, PyArrow
- **Input formats:** TXT (pipe/comma/tab delimited), CSV
- **Output format:** Parquet with gzip compression
- **File size limit:** 200MB (Streamlit Cloud free tier)

## 🚀 Deployment

This app is deployed on Streamlit Cloud. To deploy your own:

```bash
# Clone repository
git clone https://github.com/Paryay/file-converter.git

# Install dependencies
pip install -r requirements.txt

# Run locally
streamlit run converter.py
```

## 📝 License

MIT License - Free to use and modify

---

**Built with ❤️ for healthcare data professionals**
