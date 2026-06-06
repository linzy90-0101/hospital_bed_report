PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report\backend> python --version
Python 3.11.5
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report\backend> cd ../..
PS C:\个人文件\学习\人工智能\workspace_homework> cd .\hospital_bed_report\
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 -m pip install --upgrade pip
Requirement already satisfied: pip in C:\Users\Lin\AppData\Local\Programs\Python\Python311\Lib\site-packages (26.1.2)
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 -m pip install -r backend/requirements.txt
Collecting fastapi==0.95.2 (from -r backend/requirements.txt (line 1))
  Using cached fastapi-0.95.2-py3-none-any.whl.metadata (24 kB)
Collecting uvicorn==0.22.0 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Using cached uvicorn-0.22.0-py3-none-any.whl.metadata (6.3 kB)
Collecting pandas<3,>=2.1.0 (from -r backend/requirements.txt (line 3))
  Downloading pandas-2.3.3-cp311-cp311-win_amd64.whl.metadata (19 kB)
Collecting sqlmodel==0.0.8 (from -r backend/requirements.txt (line 4))
  Using cached sqlmodel-0.0.8-py3-none-any.whl.metadata (9.7 kB)
Collecting aiosqlite==0.18.0 (from -r backend/requirements.txt (line 5))
  Using cached aiosqlite-0.18.0-py3-none-any.whl.metadata (3.7 kB)
Collecting openpyxl==3.1.2 (from -r backend/requirements.txt (line 6))
  Using cached openpyxl-3.1.2-py2.py3-none-any.whl.metadata (2.5 kB)
Collecting pydantic!=1.7,!=1.7.1,!=1.7.2,!=1.7.3,!=1.8,!=1.8.1,<2.0.0,>=1.6.2 (from fastapi==0.95.2->-r backend/requirements.txt (line 1))
  WARNING: Cache entry deserialization failed, entry ignored
  WARNING: Cache entry deserialization failed, entry ignored
  Downloading pydantic-1.10.26-cp311-cp311-win_amd64.whl.metadata (156 kB)
  WARNING: Connection timed out while downloading.
  WARNING: Attempting to resume incomplete download (0 bytes/156 kB, attempt 1)
  Downloading pydantic-1.10.26-cp311-cp311-win_amd64.whl.metadata (156 kB)
Collecting starlette<0.28.0,>=0.27.0 (from fastapi==0.95.2->-r backend/requirements.txt (line 1))
  Using cached starlette-0.27.0-py3-none-any.whl.metadata (5.8 kB)
Collecting click>=7.0 (from uvicorn==0.22.0->uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Using cached click-8.4.1-py3-none-any.whl.metadata (2.6 kB)
Collecting h11>=0.8 (from uvicorn==0.22.0->uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Using cached h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
INFO: pip is looking at multiple versions of sqlmodel to determine which version is compatible with other requirements. This could take a while.
ERROR: Could not find a version that satisfies the requirement SQLAlchemy<=1.4.41,>=1.4.17 (from sqlmodel) (from versions: none)
ERROR: No matching distribution found for SQLAlchemy<=1.4.41,>=1.4.17
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3.11 -m pip install --upgrade pip
Requirement already satisfied: pip in C:\Users\Lin\AppData\Local\Programs\Python\Python311\Lib\site-packages (26.1.2)
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 -m pip install -r backend/requirements.txt
Collecting fastapi==0.95.2 (from -r backend/requirements.txt (line 1))
  Using cached fastapi-0.95.2-py3-none-any.whl.metadata (24 kB)
Collecting uvicorn==0.22.0 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Using cached uvicorn-0.22.0-py3-none-any.whl.metadata (6.3 kB)
Collecting pandas<3,>=2.1.0 (from -r backend/requirements.txt (line 3))
  Using cached pandas-2.3.3-cp311-cp311-win_amd64.whl.metadata (19 kB)
Collecting sqlmodel==0.0.8 (from -r backend/requirements.txt (line 4))
  Using cached sqlmodel-0.0.8-py3-none-any.whl.metadata (9.7 kB)
Collecting aiosqlite==0.18.0 (from -r backend/requirements.txt (line 5))
  Using cached aiosqlite-0.18.0-py3-none-any.whl.metadata (3.7 kB)
Collecting openpyxl==3.1.2 (from -r backend/requirements.txt (line 6))
  Using cached openpyxl-3.1.2-py2.py3-none-any.whl.metadata (2.5 kB)
Collecting pydantic!=1.7,!=1.7.1,!=1.7.2,!=1.7.3,!=1.8,!=1.8.1,<2.0.0,>=1.6.2 (from fastapi==0.95.2->-r backend/requirements.txt (line 1))
  WARNING: Cache entry deserialization failed, entry ignored
  WARNING: Cache entry deserialization failed, entry ignored
  Downloading pydantic-1.10.26-cp311-cp311-win_amd64.whl.metadata (156 kB)
Collecting starlette<0.28.0,>=0.27.0 (from fastapi==0.95.2->-r backend/requirements.txt (line 1))
  Using cached starlette-0.27.0-py3-none-any.whl.metadata (5.8 kB)
Collecting click>=7.0 (from uvicorn==0.22.0->uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Using cached click-8.4.1-py3-none-any.whl.metadata (2.6 kB)
Collecting h11>=0.8 (from uvicorn==0.22.0->uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Using cached h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
Collecting SQLAlchemy<=1.4.41,>=1.4.17 (from sqlmodel==0.0.8->-r backend/requirements.txt (line 4))
  Downloading SQLAlchemy-1.4.41-cp311-cp311-win_amd64.whl.metadata (10.0 kB)
Collecting sqlalchemy2-stubs (from sqlmodel==0.0.8->-r backend/requirements.txt (line 4))
  Downloading sqlalchemy2_stubs-0.0.2a38-py3-none-any.whl.metadata (3.0 kB)
Collecting et-xmlfile (from openpyxl==3.1.2->-r backend/requirements.txt (line 6))
  Downloading et_xmlfile-2.0.0-py3-none-any.whl.metadata (2.7 kB)
Collecting colorama>=0.4 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Downloading colorama-0.4.6-py2.py3-none-any.whl.metadata (17 kB)
Collecting httptools>=0.5.0 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Downloading httptools-0.8.0-cp311-cp311-win_amd64.whl.metadata (3.7 kB)
Collecting python-dotenv>=0.13 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Downloading python_dotenv-1.2.2-py3-none-any.whl.metadata (27 kB)
Collecting pyyaml>=5.1 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Downloading pyyaml-6.0.3-cp311-cp311-win_amd64.whl.metadata (2.4 kB)
Collecting watchfiles>=0.13 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Downloading watchfiles-1.2.0-cp311-cp311-win_amd64.whl.metadata (5.0 kB)
Collecting websockets>=10.4 (from uvicorn[standard]==0.22.0->-r backend/requirements.txt (line 2))
  Downloading websockets-16.0-cp311-cp311-win_amd64.whl.metadata (7.0 kB)
Collecting numpy>=1.23.2 (from pandas<3,>=2.1.0->-r backend/requirements.txt (line 3))
  Downloading numpy-2.4.6-cp311-cp311-win_amd64.whl.metadata (6.6 kB)
Collecting python-dateutil>=2.8.2 (from pandas<3,>=2.1.0->-r backend/requirements.txt (line 3))
  Using cached python_dateutil-2.9.0.post0-py2.py3-none-any.whl.metadata (8.4 kB)
Collecting pytz>=2020.1 (from pandas<3,>=2.1.0->-r backend/requirements.txt (line 3))
  Using cached pytz-2026.2-py2.py3-none-any.whl.metadata (22 kB)
Collecting tzdata>=2022.7 (from pandas<3,>=2.1.0->-r backend/requirements.txt (line 3))
  Using cached tzdata-2026.2-py2.py3-none-any.whl.metadata (1.4 kB)
Collecting typing-extensions>=4.2.0 (from pydantic!=1.7,!=1.7.1,!=1.7.2,!=1.7.3,!=1.8,!=1.8.1,<2.0.0,>=1.6.2->fastapi==0.95.2->-r backend/requirements.txt (line 1))
  Downloading typing_extensions-4.15.0-py3-none-any.whl.metadata (3.3 kB)
Collecting greenlet!=0.4.17 (from SQLAlchemy<=1.4.41,>=1.4.17->sqlmodel==0.0.8->-r backend/requirements.txt (line 4))
  Downloading greenlet-3.5.1-cp311-cp311-win_amd64.whl.metadata (3.9 kB)
Collecting anyio<5,>=3.4.0 (from starlette<0.28.0,>=0.27.0->fastapi==0.95.2->-r backend/requirements.txt (line 1))
  Downloading anyio-4.13.0-py3-none-any.whl.metadata (4.5 kB)
Collecting idna>=2.8 (from anyio<5,>=3.4.0->starlette<0.28.0,>=0.27.0->fastapi==0.95.2->-r backend/requirements.txt (line 1))
  Downloading idna-3.18-py3-none-any.whl.metadata (6.1 kB)
Collecting six>=1.5 (from python-dateutil>=2.8.2->pandas<3,>=2.1.0->-r backend/requirements.txt (line 3))
  Downloading six-1.17.0-py2.py3-none-any.whl.metadata (1.7 kB)
Downloading fastapi-0.95.2-py3-none-any.whl (56 kB)
Downloading uvicorn-0.22.0-py3-none-any.whl (58 kB)
Downloading sqlmodel-0.0.8-py3-none-any.whl (21 kB)
Downloading aiosqlite-0.18.0-py3-none-any.whl (15 kB)
Downloading openpyxl-3.1.2-py2.py3-none-any.whl (249 kB)
Downloading pandas-2.3.3-cp311-cp311-win_amd64.whl (11.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 11.3/11.3 MB 6.0 MB/s  0:00:01
Downloading pydantic-1.10.26-cp311-cp311-win_amd64.whl (2.1 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.1/2.1 MB 6.4 MB/s  0:00:00
Downloading SQLAlchemy-1.4.41-cp311-cp311-win_amd64.whl (1.6 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.6/1.6 MB 27.8 MB/s  0:00:00
Downloading starlette-0.27.0-py3-none-any.whl (66 kB)
Downloading anyio-4.13.0-py3-none-any.whl (114 kB)
Downloading click-8.4.1-py3-none-any.whl (116 kB)
Downloading colorama-0.4.6-py2.py3-none-any.whl (25 kB)
Downloading greenlet-3.5.1-cp311-cp311-win_amd64.whl (238 kB)
Downloading h11-0.16.0-py3-none-any.whl (37 kB)
Downloading httptools-0.8.0-cp311-cp311-win_amd64.whl (90 kB)
Downloading idna-3.18-py3-none-any.whl (65 kB)
Downloading numpy-2.4.6-cp311-cp311-win_amd64.whl (12.6 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 12.6/12.6 MB 5.8 MB/s  0:00:02
Downloading python_dateutil-2.9.0.post0-py2.py3-none-any.whl (229 kB)
Downloading python_dotenv-1.2.2-py3-none-any.whl (22 kB)
Downloading pytz-2026.2-py2.py3-none-any.whl (510 kB)
Downloading pyyaml-6.0.3-cp311-cp311-win_amd64.whl (158 kB)
Downloading six-1.17.0-py2.py3-none-any.whl (11 kB)
Downloading typing_extensions-4.15.0-py3-none-any.whl (44 kB)
Downloading tzdata-2026.2-py2.py3-none-any.whl (349 kB)
Downloading watchfiles-1.2.0-cp311-cp311-win_amd64.whl (290 kB)
Downloading websockets-16.0-cp311-cp311-win_amd64.whl (178 kB)
Downloading et_xmlfile-2.0.0-py3-none-any.whl (18 kB)
Downloading sqlalchemy2_stubs-0.0.2a38-py3-none-any.whl (191 kB)
Installing collected packages: pytz, websockets, tzdata, typing-extensions, six, pyyaml, python-dotenv, numpy, idna, httptools, h11, greenlet, et-xmlfile, colorama, aiosqlite, sqlalchemy2-stubs, SQLAlchemy, python-dateutil, pydantic, openpyxl, click, anyio, watchfiles, uvicorn, starlette, sqlmodel, pandas, fastapi
   ━╺━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  1/28 [websockets]  WARNING: The script websockets.exe is installed in 'C:\Users\Lin\AppData\Local\Programs\Python\Python311\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
   ━━━━━━━━╸━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  6/28 [python-dotenv]  WARNING: The script dotenv.exe is installed in 'C:\Users\Lin\AppData\Local\Programs\Python\Python311\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
   ━━━━━━━━━━╺━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  7/28 [numpy]  WARNING: The scripts f2py.exe and numpy-config.exe are installed in 'C:\Users\Lin\AppData\Local\Programs\Python\Python311\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
   ━━━━━━━━━━━╺━━━━━━━━━━━━━━━━━━━━━━━━━━━━  8/28 [idna]  WARNING: The script idna.exe is installed in 'C:\Users\Lin\AppData\Local\Programs\Python\Python311\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╺━━━━━━━━ 22/28 [watchfiles]  WARNING: The script watchfiles.exe is installed in 'C:\Users\Lin\AppData\Local\Programs\Python\Python311\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╸━━━━━━━ 23/28 [uvicorn]  WARNING: The script uvicorn.exe is installed in 'C:\Users\Lin\AppData\Local\Programs\Python\Python311\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
Successfully installed SQLAlchemy-1.4.41 aiosqlite-0.18.0 anyio-4.13.0 click-8.4.1 colorama-0.4.6 et-xmlfile-2.0.0 fastapi-0.95.2 greenlet-3.5.1 h11-0.16.0 httptools-0.8.0 idna-3.18 numpy-2.4.6 openpyxl-3.1.2 pandas-2.3.3 pydantic-1.10.26 python-dateutil-2.9.0.post0 python-dotenv-1.2.2 pytz-2026.2 pyyaml-6.0.3 six-1.17.0 sqlalchemy2-stubs-0.0.2a38 sqlmodel-0.0.8 starlette-0.27.0 typing-extensions-4.15.0 tzdata-2026.2 uvicorn-0.22.0 watchfiles-1.2.0 websockets-16.0
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report>  py -3 -m pip install openpyxl
Requirement already satisfied: openpyxl in C:\Users\Lin\AppData\Local\Programs\Python\Python311\Lib\site-packages (3.1.2)
Requirement already satisfied: et-xmlfile in C:\Users\Lin\AppData\Local\Programs\Python\Python311\Lib\site-packages (from openpyxl) (2.0.0)
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 scripts/import_data_no_pandas.py "hospital_bed_usage_data.xlsx" "backend/data/demo.db"
Import completed
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 backend/etl/aggregate_sql.py "backend/data/demo.db"
Aggregated metrics into metrics_hourly and metrics_daily
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 scripts/gen_demo_package_sql.py "backend/data/demo.db" "demo/data_package.json"
Generated demo package at demo/data_package.json
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> py -3 scripts/sample_checks_sql.py "backend/data/demo.db"
Raw occupancy rows: 59773
Aggregated occupied_beds sum (metrics_daily): 58069
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report> cd .\frontend\
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report\frontend> py -3 -m http.server 8000
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
::1 - - [06/Jun/2026 21:29:05] "GET /index.html HTTP/1.1" 200 -
::1 - - [06/Jun/2026 21:29:06] code 404, message File not found
::1 - - [06/Jun/2026 21:29:06] "GET /demo/data_package.json HTTP/1.1" 404 -
::1 - - [06/Jun/2026 21:29:06] code 404, message File not found
::1 - - [06/Jun/2026 21:29:06] "GET /favicon.ico HTTP/1.1" 404 -

Keyboard interrupt received, exiting.
PS C:\个人文件\学习\人工智能\workspace_homework\hospital_bed_report\frontend>