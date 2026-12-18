"""Source for the DA4M5G notebooks (nb1-nb3 Wednesday, nb4 Friday).

Each notebook is a list of cells:
    ("md", text)                      markdown, same in both versions
    ("code", text)                    code, same in both versions
    ("task", learner_code, solution)  code cell: learner gets the TODO stub,
                                      solution notebook + solutions/nbN.txt get the answer
    ("try", learner_code, solution)   practice blank: as task, but not in solutions/nbN.txt
"""

GCS_URL = "https://storage.googleapis.com/ingwane-da4/Superstore.csv"
PROJECT = "ingwane-da4m5"

TITLE = "# DA4 - Module 5 - Data Warehouses in the Cloud\n"

LOAD_STAGING = f'''import pandas as pd

GCS_URL = "{GCS_URL}"

# encoding='latin1' handles the accented characters in some names
# dtype=str for Postal Code keeps it as text, like CHAR(5) in SQL Server
staging = pd.read_csv(GCS_URL, encoding='latin1', dtype={{'Postal Code': str}})

# Use the same column names as Tuesday's SuperstoreStaging table: Order Date -> Order_Date
staging.columns = [col.replace(' ', '_').replace('-', '_') for col in staging.columns]

# Dates in the file are day/month/year (like SET DATEFORMAT dmy on Tuesday)
staging['Order_Date'] = pd.to_datetime(staging['Order_Date'], dayfirst=True)
staging['Ship_Date']  = pd.to_datetime(staging['Ship_Date'],  dayfirst=True)

print(f"SuperstoreStaging: {{len(staging):,}} rows, {{len(staging.columns)}} columns")'''

# --------------------------------------------------------------------------------------
# Notebook 1
# --------------------------------------------------------------------------------------
NB1 = [
("md", TITLE + """## Notebook 1: Google Colab and the Staging Table

On Tuesday you built the Superstore data warehouse by hand in SQL Server.

Today you build **the same warehouse again**, with different tools:

| | Tuesday | Today |
|---|---|---|
| Where the work runs | SQL Server on your VM | Google Colab, in your browser |
| Language | T-SQL | Python (pandas) |
| Where the warehouse ends up | `DW_Superstore_Manual` database | Your own BigQuery dataset |

By the end of the day your BigQuery warehouse should have **exactly** the same tables and row counts as Tuesday's.

---"""),
("md", """## Part 1: What is Google Colab?

Google Colaboratory (Colab) is a **free, cloud-based Python notebook environment** provided by Google.

- It runs entirely in your **browser** - nothing to install
- Each notebook runs on a **virtual machine** hosted by Google
- Notebooks are saved to your **Google Drive**
- It uses the **Jupyter notebook** format - the standard format for data work in Python

### Two types of cell

| Cell type | Purpose | How to run |
|---|---|---|
| **Text cell** | Notes and explanations | Nothing to run |
| **Code cell** | Python code | Click ▶ or press `Shift + Enter` |

### Useful keyboard shortcuts
- `Shift + Enter` - run the cell and move to the next one
- `Ctrl + Enter` - run the cell and stay on it
- `Ctrl + M B` - insert a cell below
- `Ctrl + M A` - insert a cell above"""),
("code", '''# This is a code cell. Press Shift+Enter to run it.

print("Welcome to Google Colab!")
print("You are running Python in the cloud.")'''),
("code", '''# Which machine is Colab running this on?

import platform
import os

print(f"Operating system : {platform.system()}")
print(f"Python version   : {platform.python_version()}")
print(f"Working directory: {os.getcwd()}")
print()
print("This machine is in a Google data centre.")
print("Every new Colab session gets a fresh machine - so you re-run your cells each time.")'''),
("md", """---
## Part 2: Load the Staging Table

On Tuesday you copied `Superstore.csv` to `C:\\` and used `BULK INSERT` to load it into the staging table `SuperstoreStaging`.

Today the same file is in **Google Cloud Storage** (Google's cloud file store). It is public, so pandas can read it straight from its URL.

The result is a **DataFrame** - pandas' version of a table. We call it `staging`."""),
("code", LOAD_STAGING),
("md", """---
## Part 3: Explore the Staging Table

On Tuesday you ran `SELECT COUNT(*)` and `SELECT TOP 10 *` to check the load. Here are the pandas versions."""),
("code", '''# SELECT TOP 5 * FROM SuperstoreStaging

staging.head()'''),
("code", '''# Column names and data types - compare with the CREATE TABLE SuperstoreStaging on Tuesday

staging.info()'''),
("code", '''# SELECT COUNT(*) FROM SuperstoreStaging - should be 9,994, the same as Tuesday

print(f"SuperstoreStaging has {staging.shape[0]:,} rows and {staging.shape[1]} columns")'''),
("code", '''# Any missing values?

null_counts = staging.isnull().sum()
print("Missing values per column:")
print(null_counts[null_counts > 0] if null_counts.sum() > 0 else "None")'''),
("code", '''# Summary statistics for the numeric columns

staging.describe()'''),
("md", """---
## Part 4: SQL to pandas in Six Moves

You already know SQL. pandas does the same things with different words. Six moves cover everything in Task 1.

Three pieces of Python first:

- `name = value` stores something under a name. `staging` is a name: it holds the whole table
- Text goes in quotes: `'Segment'`, `'Consumer'`
- `print(...)` shows a value. The last line of a cell is also shown without `print`

Each move below has an example to run, then a **Your turn** cell. Replace each `___` and run it."""),
("md", """### Move 1 - Pick a column

`SELECT Segment FROM SuperstoreStaging` is `staging['Segment']`: the table name, then the column name in square brackets and quotes."""),
("code", """# SELECT Segment FROM SuperstoreStaging
staging['Segment']"""),
("try", """# Your turn: show the Ship_Mode column
staging['___']""",
"""# Your turn: show the Ship_Mode column
staging['Ship_Mode']"""),
("md", """### Move 2 - DISTINCT

Add `.unique()` after the column. For DISTINCT on **several** columns, use a list of columns (double square brackets) and `.drop_duplicates()`."""),
("code", """# SELECT DISTINCT Segment FROM SuperstoreStaging
print(staging['Segment'].unique())

# SELECT DISTINCT Segment, Ship_Mode FROM SuperstoreStaging
staging[['Segment', 'Ship_Mode']].drop_duplicates()"""),
("try", """# Your turn: the distinct Categories
print(staging['___'].unique())""",
"""# Your turn: the distinct Categories
print(staging['Category'].unique())"""),
("md", """### Move 3 - COUNT(DISTINCT ...)

`.nunique()` - the **n**umber of **unique** values."""),
("code", """# SELECT COUNT(DISTINCT Segment) FROM SuperstoreStaging
staging['Segment'].nunique()"""),
("try", """# Your turn: how many distinct States?
staging['___'].___()""",
"""# Your turn: how many distinct States?
staging['State'].nunique()"""),
("md", """### Move 4 - MIN, MAX, SUM

`.min()`, `.max()` and `.sum()` after a column."""),
("code", """# SELECT SUM(Profit), MAX(Quantity) FROM SuperstoreStaging
print(staging['Profit'].sum())
print(staging['Quantity'].max())"""),
("try", """# Your turn: the smallest Discount, and the total Quantity
print(staging['___'].___())
print(staging['___'].___())""",
"""# Your turn: the smallest Discount, and the total Quantity
print(staging['Discount'].min())
print(staging['Quantity'].sum())"""),
("md", """### Move 5 - WHERE

Put the condition inside square brackets: `staging[ condition ]`. Note the **double** equals `==` for "is equal to". Store the result under a new name to use it again."""),
("code", """# SELECT * FROM SuperstoreStaging WHERE Segment = 'Consumer'
consumer = staging[staging['Segment'] == 'Consumer']
consumer.head()"""),
("try", """# Your turn: the rows where Region is 'West'
west = staging[staging['___'] == '___']
west.head()""",
"""# Your turn: the rows where Region is 'West'
west = staging[staging['Region'] == 'West']
west.head()"""),
("md", """### Move 6 - COUNT(*)

`len(...)` counts the rows."""),
("code", """# SELECT COUNT(*) FROM SuperstoreStaging WHERE Segment = 'Consumer'
len(consumer)"""),
("try", """# Your turn: how many rows are in the West?
len(___)""",
"""# Your turn: how many rows are in the West?
len(west)"""),
("md", """### The six moves

| SQL | pandas |
|---|---|
| `SELECT col` | `staging['col']` |
| `SELECT DISTINCT col` | `staging['col'].unique()` |
| `SELECT DISTINCT a, b` | `staging[['a', 'b']].drop_duplicates()` |
| `COUNT(DISTINCT col)` | `staging['col'].nunique()` |
| `MIN`, `MAX`, `SUM` | `staging['col'].min()`, `.max()`, `.sum()` |
| `WHERE col = 'x'` | `staging[staging['col'] == 'x']` |
| `COUNT(*)` | `len(...)` |"""),
("md", """---
## Part 5: Which Columns Make the Dimensions?

On Tuesday you used `SELECT DISTINCT` to see what each dimension would hold.

The pandas version is `.nunique()` (how many distinct values) and `.drop_duplicates()` (the distinct rows themselves)."""),
("code", '''# SELECT COUNT(DISTINCT ...) for some likely dimension columns

for col in ['Ship_Mode', 'Segment', 'Region', 'Category', 'Sub_Category']:
    print(f"{col:15} {staging[col].nunique():4} distinct values")'''),
("code", '''# Customers, products, orders

print(f"Distinct Customer IDs : {staging['Customer_ID'].nunique():,}")
print(f"Distinct Product IDs  : {staging['Product_ID'].nunique():,}")
print(f"Distinct Order IDs    : {staging['Order_ID'].nunique():,}")
print(f"Rows (order lines)    : {len(staging):,}")
print()
print("More rows than orders - one order can have several line items.")'''),
("md", """### Remember Tuesday's trap?

On Tuesday `dimProduct` had **1,894** rows, but there are only **1,862** distinct Product IDs.

The business key `Product_ID` is **not unique**: some Product IDs have more than one Product Name. That is why Tuesday's `dimProduct` keeps every distinct *(Product_ID, Product_Name)* pair, and why the fact table had to join on **both** columns.

Run the next cell to see it in pandas."""),
("code", '''# Distinct Product IDs vs distinct (Product ID + Product Name) pairs

ids   = staging['Product_ID'].nunique()
pairs = len(staging[['Product_ID', 'Product_Name']].drop_duplicates())

print(f"Distinct Product IDs                 : {ids:,}")
print(f"Distinct (Product ID, Product Name)  : {pairs:,}")
print(f"Product IDs with more than one name  : {pairs - ids}")'''),
("code", '''# One example - a single Product ID with two different names

names_per_id = staging.groupby('Product_ID')['Product_Name'].nunique()
example_id   = names_per_id[names_per_id > 1].index[0]

staging.loc[staging['Product_ID'] == example_id, ['Product_ID', 'Product_Name']].drop_duplicates()'''),
("md", """---
## 📝 TASK 1 - Explore the Staging Data

Use the `staging` DataFrame to answer these:

1. What are the four **Regions**?
2. What is the **date range** of orders (earliest and latest `Order_Date`)?
3. How many rows are in the **Technology** category?
4. What is the **total Sales** across all rows?
5. Tuesday's `dimGeog` has **632** rows, but there are fewer distinct Postal Codes. How many distinct Postal Codes are there, and how many distinct *(Postal_Code, City)* pairs?

Each cell has the shape of the answer. Replace each `___`, using the six moves in Part 4."""),
("task", """# Question 1 - The four Regions
print(staging['___'].___())""",
'''# Question 1 - The four Regions
print(staging['Region'].unique())'''),
("task", """# Question 2 - Date range of orders
print(staging['___'].___())
print(staging['___'].___())""",
'''# Question 2 - Date range of orders
print(staging['Order_Date'].min())
print(staging['Order_Date'].max())'''),
("task", """# Question 3 - Rows in the Technology category
tech = staging[staging['___'] == '___']
len(___)""",
'''# Question 3 - Rows in the Technology category
tech = staging[staging['Category'] == 'Technology']
len(tech)'''),
("task", """# Question 4 - Total Sales
staging['___'].___()""",
'''# Question 4 - Total Sales
staging['Sales'].sum()'''),
("task", """# Question 5 - Distinct Postal Codes vs (Postal Code, City) pairs
print(staging['___'].___())
print(len(staging[['___', '___']].drop_duplicates()))""",
'''# Question 5 - Distinct Postal Codes vs (Postal Code, City) pairs
print(staging['Postal_Code'].nunique())
print(len(staging[['Postal_Code', 'City']].drop_duplicates()))
# One postal code covers two cities - so, like Product_ID,
# Postal_Code alone cannot identify a row in dimGeog.'''),
("md", """### ✅ TASK 1 SOLUTION
"""),
("md", """---
## ☕ Break

After the break: **Notebook 2** - building the dimension and fact tables in pandas."""),
]

# --------------------------------------------------------------------------------------
# Notebook 2
# --------------------------------------------------------------------------------------
NB2 = [
("md", TITLE + """## Notebook 2: Building the Data Warehouse in Python

You are going to build Tuesday's star schema again, table by table, in pandas.

| Table | Tuesday's row count |
|---|---|
| dimShipMode | 4 |
| dimGeog | 632 |
| dimProduct | 1,894 |
| dimCustomer | 794 |
| dimDate | 1,458 |
| FACTOrderItem | 9,994 |

Same tables, same columns, same counts. If your numbers differ from Tuesday's, something is wrong.

---"""),
("md", """## From T-SQL to pandas

| Tuesday in SQL Server | Today in pandas |
|---|---|
| `CREATE TABLE` + `INSERT INTO ... SELECT` | build a DataFrame |
| `SELECT DISTINCT a, b` | `df[['a', 'b']].drop_duplicates()` |
| `ORDER BY a, b` | `.sort_values(['a', 'b'])` |
| `IDENTITY(1,1)` surrogate key | `range(1, len(df) + 1)` |
| `JOIN ... ON a = b` | `pd.merge(...)` or `df.merge(...)` |
| `SELECT COUNT(*)` | `len(df)` |

Same ideas, different tool."""),
("md", """---
## Step 0: Load the Staging Table

Colab does not remember Notebook 1, so load the staging table again."""),
("code", LOAD_STAGING),
("md", """---
## Step 1: dimShipMode (demo)

Tuesday's SQL:

```sql
INSERT INTO dimShipMode(ShipMode)
SELECT DISTINCT Ship_Mode
FROM SuperstoreStaging
ORDER BY Ship_Mode
```

In pandas this takes three steps: select the distinct values, add the surrogate key, then rename the columns to Tuesday's names."""),
("code", '''# 1. SELECT DISTINCT Ship_Mode ... ORDER BY Ship_Mode
dimShipMode = (
    staging[['Ship_Mode']]
    .drop_duplicates()
    .sort_values(['Ship_Mode'])
    .reset_index(drop=True)
)

# 2. The surrogate key - IDENTITY(1,1) on Tuesday
dimShipMode.insert(0, 'ShipMode_SK', range(1, len(dimShipMode) + 1))

# 3. Tuesday's column names
dimShipMode.columns = ['ShipMode_SK', 'ShipMode']

print(f"dimShipMode: {len(dimShipMode):,} rows (Tuesday: 4)")
dimShipMode'''),
("md", """---
## Step 2: dimProduct (demo)

Tuesday's SQL:

```sql
INSERT INTO dimProduct
SELECT DISTINCT Product_ID, Product_Name, Category, Sub_Category
FROM SuperstoreStaging
ORDER BY Product_ID, Product_Name
```

Notice that the `DISTINCT` covers **all four columns**, not just `Product_ID`. Product_ID is not unique, so we keep every distinct combination and give each one its own surrogate key."""),
("code", '''# 1. SELECT DISTINCT on all four columns, ORDER BY Product_ID, Product_Name
dimProduct = (
    staging[['Product_ID', 'Product_Name', 'Category', 'Sub_Category']]
    .drop_duplicates()
    .sort_values(['Product_ID', 'Product_Name'])
    .reset_index(drop=True)
)

# 2. Surrogate key
dimProduct.insert(0, 'Product_SK', range(1, len(dimProduct) + 1))

# 3. Tuesday's column names
dimProduct.columns = ['Product_SK', 'ProductId', 'ProductName', 'ProductCategory', 'ProductSubCategory']

print(f"dimProduct: {len(dimProduct):,} rows (Tuesday: 1,894)")
dimProduct.head()'''),
("code", '''# What if we had de-duplicated on Product_ID alone?

only_ids = staging[['Product_ID', 'Product_Name', 'Category', 'Sub_Category']].drop_duplicates(subset=['Product_ID'])

print(f"De-duplicated on Product_ID only : {len(only_ids):,} rows")
print(f"De-duplicated on all columns     : {len(dimProduct):,} rows")
print()
print("The first version silently throws away 32 product names.")'''),
("md", """---
## 📝 TASK 1 - dimCustomer and dimGeog

Use the same three steps as dimShipMode to build the next two dimensions. The dimCustomer cell has the shape filled in - replace each `___`. For dimGeog, copy your finished dimCustomer cell and change the names and columns.

**dimCustomer** - Tuesday's SQL:

```sql
INSERT INTO dimCustomer(CustomerId, CustomerName, CustomerSegment)
SELECT DISTINCT Customer_ID, Customer_Name, Segment
FROM SuperstoreStaging
ORDER BY Customer_ID, Customer_Name
```

- Surrogate key: `Customer_SK`
- Columns: `Customer_SK`, `CustomerId`, `CustomerName`, `CustomerSegment`
- Expect **794** rows

**dimGeog** - Tuesday's SQL:

```sql
INSERT INTO dimGeog
SELECT DISTINCT Country, Region, State, City, Postal_Code
FROM SuperstoreStaging
ORDER BY Country, Postal_Code, City, State
```

- Surrogate key: `Geog_SK`
- Columns: `Geog_SK`, `Country`, `Region`, `State`, `City`, `PostalCode`
- Expect **632** rows"""),
("task", '''# TASK 1a - dimCustomer

# 1. SELECT DISTINCT Customer_ID, Customer_Name, Segment ... ORDER BY Customer_ID, Customer_Name
dimCustomer = (
    staging[['___', '___', '___']]
    .drop_duplicates()
    .sort_values(['___', '___'])
    .reset_index(drop=True)
)

# 2. The surrogate key Customer_SK
dimCustomer.insert(0, '___', range(1, len(dimCustomer) + 1))

# 3. Tuesday's column names
dimCustomer.columns = ['Customer_SK', 'CustomerId', 'CustomerName', 'CustomerSegment']

print(f"dimCustomer: {len(dimCustomer):,} rows (Tuesday: 794)")
dimCustomer.head()
''',
'''# TASK 1a - dimCustomer
dimCustomer = (
    staging[['Customer_ID', 'Customer_Name', 'Segment']]
    .drop_duplicates()
    .sort_values(['Customer_ID', 'Customer_Name'])
    .reset_index(drop=True)
)
dimCustomer.insert(0, 'Customer_SK', range(1, len(dimCustomer) + 1))
dimCustomer.columns = ['Customer_SK', 'CustomerId', 'CustomerName', 'CustomerSegment']

print(f"dimCustomer: {len(dimCustomer):,} rows (Tuesday: 794)")
dimCustomer.head()'''),
("task", '''# TASK 1b - dimGeog
# Copy your dimCustomer cell here, then change:
#   dimCustomer -> dimGeog
#   the five columns and the sort order from Tuesday's SQL above
#   Customer_SK -> Geog_SK, and Tuesday's six column names

''',
'''# TASK 1b - dimGeog
dimGeog = (
    staging[['Country', 'Region', 'State', 'City', 'Postal_Code']]
    .drop_duplicates()
    .sort_values(['Country', 'Postal_Code', 'City', 'State'])
    .reset_index(drop=True)
)
dimGeog.insert(0, 'Geog_SK', range(1, len(dimGeog) + 1))
dimGeog.columns = ['Geog_SK', 'Country', 'Region', 'State', 'City', 'PostalCode']

print(f"dimGeog: {len(dimGeog):,} rows (Tuesday: 632)")
dimGeog.head()'''),
("md", """### ✅ TASK 1 SOLUTION
"""),
("md", """---
## Step 3: dimDate

On Tuesday you built dimDate with a `WHILE` loop: one `INSERT` per day, from the first `Order_Date` to the last.

pandas can generate every date in a range in one line with `pd.date_range`. Then we add the date parts as columns, as Tuesday's loop did.

Run the next three cells and read what each one does."""),
("code", '''# The date range - the same as Tuesday: MIN(Order_Date) to MAX(Order_Date)

start_date = staging['Order_Date'].min()
end_date   = staging['Order_Date'].max()

print(f"From {start_date.date()} to {end_date.date()}")'''),
("code", '''# Every day in the range - this replaces the WHILE loop

all_dates = pd.date_range(start=start_date, end=end_date, freq='D')

print(f"{len(all_dates):,} days (Tuesday: 1,458)")
print(f"{staging['Order_Date'].nunique():,} of those days have at least one order - the rest are days with no orders")'''),
("code", '''# Build dimDate with the same columns as Tuesday

dimDate = pd.DataFrame({'DateValue': all_dates})

dimDate['Day']     = dimDate['DateValue'].dt.day
dimDate['Month']   = dimDate['DateValue'].dt.month
dimDate['Quarter'] = dimDate['DateValue'].dt.quarter
dimDate['Year']    = dimDate['DateValue'].dt.year

# Week: SQL Server's DATEPART(WEEK) - week 1 starts on 1 January, and each new week starts on a Sunday
jan_1st = pd.to_datetime(dimDate['Year'].astype(str) + '-01-01')
days_before_first_sunday = (jan_1st.dt.dayofweek + 1) % 7
dimDate['Week'] = (dimDate['DateValue'].dt.dayofyear - 1 + days_before_first_sunday) // 7 + 1

# Surrogate key, then put the columns in Tuesday's order
dimDate.insert(0, 'Date_SK', range(1, len(dimDate) + 1))
dimDate = dimDate[['Date_SK', 'DateValue', 'Day', 'Week', 'Month', 'Quarter', 'Year']]

print(f"dimDate: {len(dimDate):,} rows (Tuesday: 1,458)")
dimDate.head(10)'''),
("md", """---
## Step 4: The Fact Table - FACTOrderItem

Tuesday's fact table has one row per staging row, with a surrogate key in place of each dimension's text:

| Column | Where it comes from |
|---|---|
| `Fact_SK` | New surrogate key |
| `Row_Id`, `Order_Id` | Staging |
| `Customer_SK`, `Product_SK`, `ShipMode_SK`, `Geog_SK` | Join to each dimension |
| `OrderDate_SK` | Join to dimDate on `Order_Date` |
| `ShipDate` | Staging (kept as a date) |
| `Sales`, `Qty`, `Discount`, `Profit` | Staging - the measures |

In pandas each `JOIN` is a `.merge()`. First, the trap from Tuesday."""),
("code", '''# Tuesday's first attempt joined dimProduct on Product_ID only, and dimGeog on Postal_Code only

trap = (
    staging
    .merge(dimProduct, left_on='Product_ID',  right_on='ProductId')
    .merge(dimGeog,    left_on='Postal_Code', right_on='PostalCode')
)

print(f"Rows after the single-column joins: {len(trap):,}  (staging has {len(staging):,})")
print("Each Product_ID or Postal_Code that appears twice in its dimension duplicates the staging rows that match it.")'''),
("md", """The fix is the same as Tuesday: join `dimProduct` on **Product_ID and Product_Name**, and `dimGeog` on **Postal_Code and City**.

In pandas you join on two columns by giving a list to `left_on` and `right_on`. The next cell does the two easy joins for you. Look at how it is written, then complete the task."""),
("code", '''# Start from staging, in Tuesday's order (ORDER BY Order_Date, Row_ID)
fact = staging.sort_values(['Order_Date', 'Row_ID'])

# JOIN dimCustomer c ON a.Customer_ID = c.CustomerId
fact = fact.merge(dimCustomer[['Customer_SK', 'CustomerId']], left_on='Customer_ID', right_on='CustomerId')

# JOIN dimShipMode s ON a.Ship_Mode = s.ShipMode
fact = fact.merge(dimShipMode, left_on='Ship_Mode', right_on='ShipMode')

# JOIN dimDate d ON a.Order_Date = d.DateValue
fact = fact.merge(dimDate[['Date_SK', 'DateValue']], left_on='Order_Date', right_on='DateValue')

print(f"After joining dimCustomer, dimShipMode and dimDate: {len(fact):,} rows")'''),
("md", """---
## 📝 TASK 2 - Join dimProduct and dimGeog

Add the last two joins to `fact`, each on **two** columns:

- `dimProduct`: staging `Product_ID` and `Product_Name` = dimProduct `ProductId` and `ProductName`
- `dimGeog`: staging `Postal_Code` and `City` = dimGeog `PostalCode` and `City`

Only bring in the columns you need from each dimension, as the cell above does.

After both joins `fact` must still have **9,994** rows. If it has more, check your join columns."""),
("task", '''# TASK 2 - Join dimProduct on two columns
fact = fact.merge(
    dimProduct[['Product_SK', 'ProductId', 'ProductName']],
    left_on=['___', '___'],
    right_on=['___', '___']
)

# TASK 2 - Join dimGeog on two columns
fact = fact.merge(
    dimGeog[['___', '___', '___']],
    left_on=['___', '___'],
    right_on=['___', '___']
)

print(f"After all joins: {len(fact):,} rows (should be 9,994)")
''',
'''# TASK 2 - Join dimProduct on two columns
fact = fact.merge(
    dimProduct[['Product_SK', 'ProductId', 'ProductName']],
    left_on=['Product_ID', 'Product_Name'],
    right_on=['ProductId', 'ProductName']
)

# TASK 2 - Join dimGeog on two columns
fact = fact.merge(
    dimGeog[['Geog_SK', 'PostalCode', 'City']],
    left_on=['Postal_Code', 'City'],
    right_on=['PostalCode', 'City']
)

print(f"After all joins: {len(fact):,} rows (should be 9,994)")'''),
("md", """### ✅ TASK 2 SOLUTION
"""),
("code", '''# Keep only the fact table's columns, with Tuesday's names

FACTOrderItem = pd.DataFrame({
    'Row_Id':       fact['Row_ID'],
    'Order_Id':     fact['Order_ID'],
    'Customer_SK':  fact['Customer_SK'],
    'Product_SK':   fact['Product_SK'],
    'ShipMode_SK':  fact['ShipMode_SK'],
    'Geog_SK':      fact['Geog_SK'],
    'OrderDate_SK': fact['Date_SK'],
    'ShipDate':     fact['Ship_Date'],
    'Sales':        fact['Sales'],
    'Qty':          fact['Quantity'],
    'Discount':     fact['Discount'],
    'Profit':       fact['Profit'],
}).sort_values(['OrderDate_SK', 'Row_Id']).reset_index(drop=True)

# Fact_SK - the fact table's own surrogate key
FACTOrderItem.insert(0, 'Fact_SK', range(1, len(FACTOrderItem) + 1))

print(f"FACTOrderItem: {len(FACTOrderItem):,} rows, {len(FACTOrderItem.columns)} columns")
FACTOrderItem.head()'''),
("md", """---
## Step 5: Is It the Same Warehouse?

On Tuesday you finished with a check of every table's count against the expected count. Here it is in pandas."""),
("code", '''# Tuesday's final check

expected = {
    'SuperstoreStaging': (staging,       9994),
    'dimShipMode':       (dimShipMode,   4),
    'dimGeog':           (dimGeog,       632),
    'dimProduct':        (dimProduct,    1894),
    'dimCustomer':       (dimCustomer,   794),
    'dimDate':           (dimDate,       1458),
    'FACTOrderItem':     (FACTOrderItem, 9994),
}

print(f"{'table':20}{'actual':>8}{'expected':>10}")
for name, (table, count) in expected.items():
    flag = "✅" if len(table) == count else "❌"
    print(f"{name:20}{len(table):>8,}{count:>10,}  {flag}")'''),
("md", """---
## 📝 TASK 3 - Check the Measures

Matching row counts is a good start, but a warehouse can have the right number of rows and still the wrong numbers in them.

1. Is the total **Qty** in `FACTOrderItem` the same as the total `Quantity` in `staging`?
2. Is the total **Sales** the same? (Round both to 2 decimal places before comparing - why do you think that is needed?)
3. Does every row in `FACTOrderItem` have a value in each `_SK` column? (Hint: `.isnull().sum()`)
4. **Stretch:** which **Year** had the highest total Sales? (Hint: merge `FACTOrderItem` with `dimDate` on `OrderDate_SK` = `Date_SK`, then `groupby`)"""),
("task", """# TASK 3 - Question 1: Total Qty
print(staging['Quantity'].sum())
print(FACTOrderItem['___'].___())""",
'''# TASK 3 - Question 1: Total Qty
print(f"Staging Quantity : {staging['Quantity'].sum():,}")
print(f"Fact Qty         : {FACTOrderItem['Qty'].sum():,}")
print(f"Match            : {staging['Quantity'].sum() == FACTOrderItem['Qty'].sum()}")'''),
("task", """# TASK 3 - Question 2: Total Sales - round(value, 2) rounds to 2 decimal places
print(round(staging['Sales'].sum(), 2))
print(round(FACTOrderItem['___'].___(), 2))""",
'''# TASK 3 - Question 2: Total Sales
staging_sales = round(staging['Sales'].sum(), 2)
fact_sales    = round(FACTOrderItem['Sales'].sum(), 2)
print(f"Staging Sales : ${staging_sales:,.2f}")
print(f"Fact Sales    : ${fact_sales:,.2f}")
print(f"Match         : {staging_sales == fact_sales}")
# Sales is a floating-point number. Adding the same values up in a different
# order can give a tiny difference in the last decimal places, so round first.'''),
("task", """# TASK 3 - Question 3: Missing surrogate keys
FACTOrderItem.___().sum()""",
'''# TASK 3 - Question 3: Missing surrogate keys
FACTOrderItem.isnull().sum()
# Every column shows 0 - no missing surrogate keys (or anything else)'''),
("task", "# TASK 3 - Question 4 (stretch): Year with the highest Sales\n\n",
'''# TASK 3 - Question 4 (stretch): Year with the highest Sales
sales_by_year = (
    FACTOrderItem
    .merge(dimDate[['Date_SK', 'Year']], left_on='OrderDate_SK', right_on='Date_SK')
    .groupby('Year')['Sales']
    .sum()
    .round(2)
    .sort_values(ascending=False)
)
print(sales_by_year)'''),
("md", """### ✅ TASK 3 SOLUTION
"""),
("md", """---
## 🔁 What Have We Built?

The same star schema as Tuesday, built with a different tool:

| Table | Type | Rows |
|---|---|---|
| SuperstoreStaging | Staging | 9,994 |
| dimShipMode | Dimension | 4 |
| dimGeog | Dimension | 632 |
| dimProduct | Dimension | 1,894 |
| dimCustomer | Dimension | 794 |
| dimDate | Dimension | 1,458 |
| FACTOrderItem | Fact | 9,994 |

So far it only exists in this Colab session's memory. **Notebook 3** loads it into BigQuery, where it stays."""),
]

# --------------------------------------------------------------------------------------
# Notebook 3
# --------------------------------------------------------------------------------------
REBUILD = LOAD_STAGING + '''

def make_dim(columns, sort_by, names, sk):
    """SELECT DISTINCT columns ORDER BY sort_by, add a surrogate key, rename to Tuesday's names."""
    dim = staging[columns].drop_duplicates().sort_values(sort_by).reset_index(drop=True)
    dim.columns = names
    dim.insert(0, sk, range(1, len(dim) + 1))
    return dim

dimShipMode = make_dim(['Ship_Mode'], ['Ship_Mode'], ['ShipMode'], 'ShipMode_SK')
dimGeog     = make_dim(['Country', 'Region', 'State', 'City', 'Postal_Code'], ['Country', 'Postal_Code', 'City', 'State'],
                       ['Country', 'Region', 'State', 'City', 'PostalCode'], 'Geog_SK')
dimProduct  = make_dim(['Product_ID', 'Product_Name', 'Category', 'Sub_Category'], ['Product_ID', 'Product_Name'],
                       ['ProductId', 'ProductName', 'ProductCategory', 'ProductSubCategory'], 'Product_SK')
dimCustomer = make_dim(['Customer_ID', 'Customer_Name', 'Segment'], ['Customer_ID', 'Customer_Name'],
                       ['CustomerId', 'CustomerName', 'CustomerSegment'], 'Customer_SK')

# dimDate - every day from the first to the last Order_Date
dimDate = pd.DataFrame({'DateValue': pd.date_range(staging['Order_Date'].min(), staging['Order_Date'].max(), freq='D')})
dimDate['Day']     = dimDate['DateValue'].dt.day
dimDate['Month']   = dimDate['DateValue'].dt.month
dimDate['Quarter'] = dimDate['DateValue'].dt.quarter
dimDate['Year']    = dimDate['DateValue'].dt.year
jan_1st = pd.to_datetime(dimDate['Year'].astype(str) + '-01-01')
dimDate['Week'] = (dimDate['DateValue'].dt.dayofyear - 1 + (jan_1st.dt.dayofweek + 1) % 7) // 7 + 1
dimDate.insert(0, 'Date_SK', range(1, len(dimDate) + 1))
dimDate = dimDate[['Date_SK', 'DateValue', 'Day', 'Week', 'Month', 'Quarter', 'Year']]

# FACTOrderItem - product joined on ID + name, geography on postal code + city
fact = (
    staging.sort_values(['Order_Date', 'Row_ID'])
    .merge(dimCustomer[['Customer_SK', 'CustomerId']], left_on='Customer_ID', right_on='CustomerId')
    .merge(dimShipMode, left_on='Ship_Mode', right_on='ShipMode')
    .merge(dimDate[['Date_SK', 'DateValue']], left_on='Order_Date', right_on='DateValue')
    .merge(dimProduct[['Product_SK', 'ProductId', 'ProductName']], left_on=['Product_ID', 'Product_Name'], right_on=['ProductId', 'ProductName'])
    .merge(dimGeog[['Geog_SK', 'PostalCode', 'City']], left_on=['Postal_Code', 'City'], right_on=['PostalCode', 'City'])
)
FACTOrderItem = pd.DataFrame({
    'Row_Id': fact['Row_ID'], 'Order_Id': fact['Order_ID'],
    'Customer_SK': fact['Customer_SK'], 'Product_SK': fact['Product_SK'], 'ShipMode_SK': fact['ShipMode_SK'],
    'Geog_SK': fact['Geog_SK'], 'OrderDate_SK': fact['Date_SK'], 'ShipDate': fact['Ship_Date'],
    'Sales': fact['Sales'], 'Qty': fact['Quantity'], 'Discount': fact['Discount'], 'Profit': fact['Profit'],
}).sort_values(['OrderDate_SK', 'Row_Id']).reset_index(drop=True)
FACTOrderItem.insert(0, 'Fact_SK', range(1, len(FACTOrderItem) + 1))

print()
for name, table in [('dimShipMode', dimShipMode), ('dimGeog', dimGeog), ('dimProduct', dimProduct),
                    ('dimCustomer', dimCustomer), ('dimDate', dimDate), ('FACTOrderItem', FACTOrderItem)]:
    print(f"{name:15}{len(table):>7,} rows")'''

NB3 = [
("md", TITLE + """## Notebook 3: Loading the Warehouse into BigQuery

Notebook 2 built the warehouse in memory. This notebook loads it into **BigQuery**, Google Cloud's data warehouse service, where it stays after Colab closes.

This is the warehouse you will use for the rest of the week: on Thursday you build a reporting layer on top of it, and on Friday you test it.

---"""),
("md", """## What is BigQuery?

- A fully managed data warehouse - no server to install or look after
- Built for **analytical (OLAP) queries** over large tables
- You query it with **SQL**
- It is organised as **Project → Dataset → Table**

| SQL Server | BigQuery |
|---|---|
| Server | Project (we all share `""" + PROJECT + """`) |
| Database (`DW_Superstore_Manual`) | Dataset (yours is `yourname_dw`) |
| Table | Table |
| SSMS | BigQuery console, in the browser |"""),
("md", """---
## Step 0: Rebuild the Warehouse

A new notebook starts with an empty memory, so this cell rebuilds everything from Notebook 2 in one go. It is the same code, made shorter."""),
("code", REBUILD),
("md", """---
## Step 1: Sign In to Google Cloud

Run the cell and sign in with the Google account your trainer added to the project. Click **Allow** when asked. Colab uses your account to prove who you are to BigQuery."""),
("code", '''from google.colab import auth
auth.authenticate_user()

print("✅ Signed in")'''),
("md", """---
## Step 2: Create Your Own Dataset

Everyone shares one project, so each person needs their **own dataset** - otherwise you would overwrite each other's tables.

Put your first name in `YOUR_NAME` (lowercase, no spaces), then run the cell. Running it again is safe - it will not delete anything."""),
("code", f'''from google.cloud import bigquery

YOUR_NAME = "yourname"        # <- change this, e.g. "sarah"

PROJECT_ID = "{PROJECT}"
DATASET_ID = f"{{YOUR_NAME}}_dw"

client = bigquery.Client(project=PROJECT_ID)

dataset = bigquery.Dataset(f"{{PROJECT_ID}}.{{DATASET_ID}}")
dataset.location = "US"       # the same location as Thursday's public datasets
client.create_dataset(dataset, exists_ok=True)

print(f"✅ Your dataset: {{PROJECT_ID}}.{{DATASET_ID}}")'''),
("md", """---
## Step 3: Load the Tables

Each table is loaded with `load_table_from_dataframe`. `WRITE_TRUNCATE` means "replace the table if it is already there" - like the `DROP TABLE IF EXISTS` / `TRUNCATE TABLE` you used on Tuesday, so you can re-run this safely.

The staging table is loaded too: on Friday you will test the warehouse against it."""),
("code", '''def load_table(df, table_name):
    """Load a DataFrame into a table in your dataset, replacing it if it exists."""
    df = df.copy()
    # Store date-time columns as plain DATEs, like Tuesday's tables
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].dt.date
    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    job = client.load_table_from_dataframe(df, f"{PROJECT_ID}.{DATASET_ID}.{table_name}", job_config=job_config)
    job.result()   # wait for the load to finish
    print(f"✅ {table_name:18} {len(df):>6,} rows")

load_table(staging,       "SuperstoreStaging")
load_table(dimShipMode,   "dimShipMode")
load_table(dimGeog,       "dimGeog")
load_table(dimProduct,    "dimProduct")
load_table(dimCustomer,   "dimCustomer")
load_table(dimDate,       "dimDate")
load_table(FACTOrderItem, "FACTOrderItem")'''),
("md", """---
## Step 4: Query Your Warehouse with SQL

From here on the queries run **in BigQuery**, not in pandas.

The `run` helper below sets your dataset as the default, so you can write `FROM FACTOrderItem` just as you did in SQL Server."""),
("code", '''def run(sql):
    """Run SQL in BigQuery against your dataset and return the result as a table."""
    job_config = bigquery.QueryJobConfig(default_dataset=f"{PROJECT_ID}.{DATASET_ID}")
    return client.query(sql, job_config=job_config).to_dataframe()

print("run() is ready")'''),
("code", '''# Tuesday's final check - the same SQL, now running in BigQuery

run("""
SELECT 'SuperstoreStaging' AS table_name, COUNT(*) AS actual, 9994 AS expected FROM SuperstoreStaging
UNION ALL SELECT 'dimShipMode',   COUNT(*), 4    FROM dimShipMode
UNION ALL SELECT 'dimGeog',       COUNT(*), 632  FROM dimGeog
UNION ALL SELECT 'dimProduct',    COUNT(*), 1894 FROM dimProduct
UNION ALL SELECT 'dimCustomer',   COUNT(*), 794  FROM dimCustomer
UNION ALL SELECT 'dimDate',       COUNT(*), 1458 FROM dimDate
UNION ALL SELECT 'FACTOrderItem', COUNT(*), 9994 FROM FACTOrderItem
""")'''),
("code", '''# Sales by product category - a JOIN, written exactly as in SQL Server

run("""
SELECT p.ProductCategory,
       COUNT(*)                AS order_lines,
       ROUND(SUM(f.Sales), 2)  AS total_sales,
       ROUND(SUM(f.Profit), 2) AS total_profit
FROM FACTOrderItem f
JOIN dimProduct p ON f.Product_SK = p.Product_SK
GROUP BY p.ProductCategory
ORDER BY total_sales DESC
""")'''),
("code", '''# Sales by year - using dimDate, as Tuesday's demo explained

run("""
SELECT d.Year,
       COUNT(*)               AS order_lines,
       ROUND(SUM(f.Sales), 2) AS total_sales
FROM FACTOrderItem f
JOIN dimDate d ON f.OrderDate_SK = d.Date_SK
GROUP BY d.Year
ORDER BY d.Year
""")'''),
("md", """---
## 📝 TASK 1 - Query Your Warehouse

Write SQL inside `run(\"\"\" ... \"\"\")` to answer:

1. How many rows are in **dimCustomer**?
2. What are the total **Sales** and **Profit** for each **Region**? (join to `dimGeog`)
3. Who are the **top 5 customers** by total Sales? (join to `dimCustomer`)
4. **Stretch:** Which **ship mode** has the highest average number of days between order and shipping? (join to `dimShipMode` and `dimDate`; `DATE_DIFF(ShipDate, DateValue, DAY)` gives the days between two dates)"""),
("task", '''# TASK 1 - Question 1: Rows in dimCustomer

run("""

""")''',
'''# TASK 1 - Question 1: Rows in dimCustomer
run("""
SELECT COUNT(*) AS customers
FROM dimCustomer
""")'''),
("task", '''# TASK 1 - Question 2: Sales and Profit by Region

run("""

""")''',
'''# TASK 1 - Question 2: Sales and Profit by Region
run("""
SELECT g.Region,
       ROUND(SUM(f.Sales), 2)  AS total_sales,
       ROUND(SUM(f.Profit), 2) AS total_profit
FROM FACTOrderItem f
JOIN dimGeog g ON f.Geog_SK = g.Geog_SK
GROUP BY g.Region
ORDER BY total_sales DESC
""")'''),
("task", '''# TASK 1 - Question 3: Top 5 customers by Sales

run("""

""")''',
'''# TASK 1 - Question 3: Top 5 customers by Sales
run("""
SELECT c.CustomerName,
       ROUND(SUM(f.Sales), 2) AS total_sales
FROM FACTOrderItem f
JOIN dimCustomer c ON f.Customer_SK = c.Customer_SK
GROUP BY c.CustomerName
ORDER BY total_sales DESC
LIMIT 5
""")'''),
("task", '''# TASK 1 - Question 4 (stretch): Average days to ship, by ship mode

run("""

""")''',
'''# TASK 1 - Question 4 (stretch): Average days to ship, by ship mode
run("""
SELECT s.ShipMode,
       ROUND(AVG(DATE_DIFF(f.ShipDate, d.DateValue, DAY)), 1) AS avg_days_to_ship
FROM FACTOrderItem f
JOIN dimShipMode s ON f.ShipMode_SK  = s.ShipMode_SK
JOIN dimDate     d ON f.OrderDate_SK = d.Date_SK
GROUP BY s.ShipMode
ORDER BY avg_days_to_ship DESC
""")'''),
("md", """### ✅ TASK 1 SOLUTION
"""),
("md", """---
## Step 5: Your Warehouse in the BigQuery Console

Open a new browser tab and go to **https://console.cloud.google.com/bigquery?project=""" + PROJECT + """**

1. In the **Explorer** panel, expand project `""" + PROJECT + """`
2. Find your dataset `yourname_dw` and expand it - all seven tables are there. Not there? Click **Refresh** at the top of the panel
3. Click `FACTOrderItem` and look at the **Schema**, **Details** and **Preview** tabs
4. Run a query in the console - here you need the full name, `` `""" + PROJECT + """.yourname_dw.FACTOrderItem` ``:

```sql
SELECT COUNT(*) FROM `""" + PROJECT + """.yourname_dw.FACTOrderItem`
```

No Python needed: the warehouse now lives in BigQuery."""),
("md", """---
## 🔁 Day Recap

| Step | Tuesday | Today |
|---|---|---|
| Extract | `BULK INSERT` from `C:\\Superstore.csv` | pandas reads the file from Cloud Storage |
| Transform | `SELECT DISTINCT`, `JOIN`, `WHILE` loop | `drop_duplicates`, `merge`, `date_range` |
| Load | `INSERT INTO` tables in SQL Server | `load_table_from_dataframe` into BigQuery |
| Check | `SELECT COUNT(*)` against expected counts | The same check, in pandas and in BigQuery |

The same warehouse, built twice with two sets of tools. Extract, transform, load - **ETL** - is the same whatever the tool.

---

## 👀 Next

After the break, Lab 1: how BigQuery charges for queries, and how to keep them cheap.

Tomorrow:

- Partitioning and clustering large tables
- A **reporting layer**: views on top of *your* warehouse, ready for a reporting tool
- Machine learning inside BigQuery with SQL"""),
]

# ------------------------------------------------------------------------------------------
# Notebook 4 - Friday: testing the warehouse with assert
# ------------------------------------------------------------------------------------------
NB4 = [
("md", TITLE + """## Notebook 4 - Testing Your Warehouse

All week you have checked your warehouse by looking at counts. Today you write those checks down as **tests**, so they can run themselves.

By the end of this notebook you will be able to:

- Write a test with `assert` that passes or fails on its own
- Compare your warehouse with the source data
- Find problems that a matching row count hides
- Decide what to do when a test fails

> **First:** click **File -> Save a copy in Drive** and work in the copy."""),
("md", """---
## Step 1: Connect to Your Warehouse

Change `YOUR_NAME` to the name you used on Wednesday, then run the cell. If Colab asks you to sign in, use the account you use for BigQuery."""),
("code", f'''from google.colab import auth
from google.cloud import bigquery

YOUR_NAME = "yourname"        # <- change this, the same as on Wednesday

auth.authenticate_user()

PROJECT_ID = "{PROJECT}"
DATASET_ID = f"{{YOUR_NAME}}_dw"
client = bigquery.Client(project=PROJECT_ID)

def run(sql):
    """Run SQL in BigQuery against your dataset and return the result as a table."""
    job_config = bigquery.QueryJobConfig(default_dataset=f"{{PROJECT_ID}}.{{DATASET_ID}}")
    return client.query(sql, job_config=job_config).to_dataframe()

def value(sql):
    """Run SQL that returns one number, and return just that number."""
    return run(sql).iloc[0, 0]

print(f"✅ Connected. FACTOrderItem has {{value('SELECT COUNT(*) FROM FACTOrderItem'):,}} rows")'''),
("md", """---
## Step 2: Two Tests That Are Ready to Run

`assert` checks that something is true:

```python
assert something_true, "message to show if it is not"
```

- If it is true, nothing happens and Python carries on
- If it is false, Python stops with an `AssertionError` and shows your message

**Test 1:** does the fact table have the same number of rows as the source?"""),
("code", '''# Test 1 - Row counts match
staging_rows = value("SELECT COUNT(*) FROM SuperstoreStaging")
fact_rows    = value("SELECT COUNT(*) FROM FACTOrderItem")

assert staging_rows == fact_rows, f"Rows don't match: staging {staging_rows}, fact {fact_rows}"
print(f"✅ Row counts match: {fact_rows:,}")'''),
("md", """**Test 2:** does the sales total match the source?

`Sales` is a floating-point number. Adding the same values up in a different order can change the last few decimal places, so round both totals before you compare them."""),
("code", '''# Test 2 - Sales totals match
staging_sales = value("SELECT ROUND(SUM(Sales), 2) FROM SuperstoreStaging")
fact_sales    = value("SELECT ROUND(SUM(Sales), 2) FROM FACTOrderItem")

assert staging_sales == fact_sales, f"Sales don't match: staging {staging_sales}, fact {fact_sales}"
print(f"✅ Sales match: {fact_sales:,.2f}")'''),
("md", """---
## 📝 Step 3: Two Tests to Finish

Both tests so far passed. Does that mean the data is right?

Both of these tests **count the bad rows**. There should be none, so the test is `== 0`. Replace each `___`, then run the cell.

**Test 3:** an order should list each product once. Is any product listed twice on the same order?"""),
("task", '''# Test 3 - No repeated order lines
repeated = value("""
SELECT COUNT(*)
FROM (
    SELECT Order_ID, Product_Name
    FROM SuperstoreStaging
    GROUP BY ___, ___
    HAVING COUNT(*) > 1
) AS repeated_lines
""")

assert repeated == 0, f"{repeated} orders list the same product twice"
print("✅ No repeated order lines")''',
'''# Test 3 - No repeated order lines
repeated = value("""
SELECT COUNT(*)
FROM (
    SELECT Order_ID, Product_Name
    FROM SuperstoreStaging
    GROUP BY Order_ID, Product_Name
    HAVING COUNT(*) > 1
) AS repeated_lines
""")

assert repeated == 0, f"{repeated} orders list the same product twice"
print("✅ No repeated order lines")'''),
("md", """**It should fail.** The test is right, and it has found something in the data. Look at two of those orders:"""),
("code", '''# Look at the rows behind the failed test
run("""
SELECT Row_ID, Order_ID, Product_Name, Quantity, Sales, Profit
FROM SuperstoreStaging
WHERE Order_ID IN ('US-2014-150119', 'CA-2016-137043')
ORDER BY Order_ID, Product_Name, Row_ID
""")'''),
("md", """Which order has a **real** duplicate, and which could be two genuine lines? How can you tell?

**Test 4:** an order sent "Same Day" should have the same ship date and order date. Which comparison finds the rows that break this rule?"""),
("task", '''# Test 4 - Same Day orders are shipped on the same day
late = value("""
SELECT COUNT(*)
FROM SuperstoreStaging
WHERE Ship_Mode = 'Same Day'
  AND Ship_Date ___ Order_Date
""")

assert late == 0, f"{late} 'Same Day' order lines were not shipped on the same day"
print("✅ Same Day means the same day")''',
'''# Test 4 - Same Day orders are shipped on the same day
late = value("""
SELECT COUNT(*)
FROM SuperstoreStaging
WHERE Ship_Mode = 'Same Day'
  AND Ship_Date <> Order_Date
""")

assert late == 0, f"{late} 'Same Day' order lines were not shipped on the same day"
print("✅ Same Day means the same day")'''),
("md", """### ✅ STEP 3 SOLUTION
"""),
("md", """---
## 🛑 Stop Here

Two tests pass and two fail. Your code is right: the **data** has problems.

Post in the chat: **which order is the real duplicate, and who would you tell?**

You carry on with the next step after you have built MegaCube."""),
("md", """---
## Step 4: After MegaCube - Is It Safe to Report From?

Come back here when you have built the `MegaCube` view in BigQuery. If Colab has disconnected, run Step 1 again first."""),
("code", '''# Test 5 - MegaCube gives the same sales total as the source
staging_sales = value("SELECT ROUND(SUM(Sales), 2) FROM SuperstoreStaging")
cube_sales    = value("SELECT ROUND(SUM(Total_Sales), 2) FROM MegaCube")

assert staging_sales == cube_sales, f"Sales don't match: staging {staging_sales}, MegaCube {cube_sales}"
print(f"✅ MegaCube is safe to report from: {cube_sales:,.2f}")'''),
("md", """---
## ⭐ Finished Early?

In a real job you would run every test after each load and read one report. Run this cell, then add tests of your own. Each query counts bad rows, so every answer should be 0.

Ideas:

- Customer IDs that don't match the pattern: `WHERE NOT REGEXP_CONTAINS(CustomerId, r'^[A-Z]{2}-[0-9]{5}$')` on `dimCustomer`
- Orders shipped **before** they were ordered, on `SuperstoreStaging`"""),
("code", '''tests = {
    "Repeated order lines": """
        SELECT COUNT(*) FROM (
            SELECT Order_ID, Product_Name FROM SuperstoreStaging
            GROUP BY Order_ID, Product_Name HAVING COUNT(*) > 1
        ) AS repeated_lines""",
    "Postal codes without 5 digits": """
        SELECT COUNT(*) FROM dimGeog WHERE LENGTH(PostalCode) <> 5""",
    # add your own tests here
}

for name, sql in tests.items():
    bad = value(sql)
    print("✅" if bad == 0 else "❌", name, "-", bad, "found")'''),
]

NOTEBOOKS = {"nb1": NB1, "nb2": NB2, "nb3": NB3, "nb4": NB4}
