T20 CRICKET DATA WAREHOUSE & ANALYTICS STACK
PROJECT SUMMARY This project is a complete end-to-end Data Engineering and Analytics solution. It automates the ingestion of 700,000+ rows of T20 International cricket data into a professional-grade PostgreSQL database and visualizes the results through an interactive Python-based dashboard.

THE TECH STACK

Database: PostgreSQL (Containerized via Docker)

ETL Pipeline: Python 3.12 (Pandas, SQLAlchemy)

Dashboard: Streamlit & Plotly

Infrastructure: Docker Compose

DATA PIPELINE ARCHITECTURE (ETL) The Python ETL script ('load_data.py') performs the following:

Extraction: Reads raw cricket CSV data.

Transformation: Cleans date formats, standardizes team names, and handles schema alignment.

Loading: Uses a "Chunking Strategy" (50,000 rows per batch) to ensure the 65MB+ dataset can be processed on any machine without crashing the RAM.

DATABASE DESIGN The data is stored in a relational warehouse ('cricket_warehouse') with two main tables:

matchwise_data: Metadata for every match (Dates, Teams, Venues).

deliverywise_data: Fact table containing all 704,555 ball-by-ball records.

Optimization: Indexed on 'match_id' for lightning-fast dashboard filtering.

HOW TO RUN THE PROJECT Step 1: Start the Database $ docker-compose up -d

Step 2: Install Python Dependencies $ pip install pandas sqlalchemy psycopg2-binary streamlit plotly

Step 3: Run the ETL Pipeline $ python load_data.py

Step 4: Launch the Dashboard $ streamlit run dashboard.py

DASHBOARD FEATURES

Real-time SQL queries: Pulls match data directly from Postgres based on user selection.

Worm Charts: Visualizes cumulative run progression for both innings.

Performance Metrics: Tracks total runs, wickets, extras, and boundary counts.

Caching: Uses Streamlit's @st.cache_data to ensure instant loading of previously viewed matches.

PORTFOLIO HIGHLIGHTS

Demonstrates Full-Stack Data Engineering (Infrastructure to UI).

Proves capability in managing containerized environments (Docker).

Showcases "Big Data" handling techniques (Pandas Chunking).