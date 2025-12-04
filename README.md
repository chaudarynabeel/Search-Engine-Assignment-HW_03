# **Information Retrieval System**

This Python-based system allows you to search and rank documents from a CSV dataset using TF-IDF vectorization and cosine similarity. Users can enter queries interactively to retrieve the most relevant documents.

---

## **Features**

* Loads documents from a CSV file with multiple encoding support.

* Automatically detects the appropriate text column (e.g., `text`, `article`, `content`, `body`).

* Cleans text by lowercasing and removing punctuation.

* Builds a TF-IDF index for efficient retrieval.

* Computes cosine similarity between queries and documents.

* Displays top-N relevant documents interactively.

---

## **Requirements**

* Python 3+

Required Python packages (install via `pip install -r requirements.txt`):

`pandas`
`scikit-learn`

* 

---

## **File Structure**

`Information Retrieval System/`  
`│`  
`├─ Data/`  
`│   └─ Articles.csv       # Your CSV dataset`  
`│`  
`├─ main.py                # Main script containing code`  
`├─ requirements.txt       # Python dependencies`  
`└─ README.md`

---

## **Usage Instructions**

1. **Prepare the dataset**  
    Place your CSV file in the `Data/` folder. Ensure it has a text column named one of:  
    `text`, `article`, `content`, `body` (case-insensitive).

2. **Install dependencies**

`pip install -r requirements.txt`

3. **Run the script**

`python main.py`

4. **Interact with the system**

   * Enter your query in the console when prompted.

   * To exit, type: `exit`.

5. **Sample interaction**

`Enter query or exit: Karachi transport fares`  
`Doc 0 | Score: 0.9123`  
`KARACHI: The Sindh government has decided to bring down public transport fares by 7 per cent due to massive reduction in petroleum product prices by the federal government, Geo News reported. Sources said reduction in fares will be applicable on public transport, rickshaw, taxi and other means of traveling. Meanwhile, Karachi Transport Ittehad (KTI) has refused to abide by the government decision. KTI President Irshad Bukhari said the commuters are charged the lowest fares in Karachi as compared to other parts of the country`  
`...`

`Doc 1 | Score: 0.8765`  
`HONG KONG: Asian markets started 2015 on an upswing in limited trading on Friday, with mainland Chinese stocks surging in Hong Kong on speculation Beijing may ease monetary policy to boost slowing growth. Hong Kong rose 1.07 percent, closing 252.78 points higher at 23857.82. Seoul closed up 0.57 percent, rising 10.85 points to 1,926.44, while Sydney gained 0.46 percent, or 24.89 points, to close at 5,435.9. Singapore edged up 0.19 percent, gaining 6.39 points to 3,371.54`
`...`

`Enter query or exit: exit`

---

## **Code Overview**

* `load_information(csv_path)` – Loads CSV and extracts text documents.

* `clean_text(text)` – Converts text to lowercase and removes punctuation.

* TF-IDF indexing – Vectorizes all cleaned documents.

* `search_document(query, top_n=5)` – Processes user query, computes cosine similarity, and prints top results.

---

## **Notes / Tips**

* Ensure CSV encoding is supported (`utf-8`, `latin1`, `ISO-8859-1`, `cp1252`).

* Modify `text_columns` list in `main.py` if your dataset uses different column names.

* Adjust `top_n` in `search_document()` to control the number of results displayed.

