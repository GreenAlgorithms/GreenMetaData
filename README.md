# MetaGreenData

## Usage

1. Create a virtual environment.

```
python3 -m venv .venv
```

2. Activate the virtual environment.

```
source .venv/bin/activate
```

3. Install requirements.

```
pip install -r requirements.txt
```

4. Run the Django server.

```
python3 manage.py runserver
```

## Installing new packages

You can install a new package using `pip install <package_name>`. Then freeze 
the same using `pip freeze > requirements.txt`.

## Totals, not "per unit" results

The impact values in a GreenMetaData file, such as energy, carbon and water, are
overall totals for the computing work being reported. They are not divided by a
functional unit.

A functional unit is a chosen unit of work, such as one user, one API call or one
job. The [Software Carbon Intensity (SCI) specification](https://sci.greensoftware.foundation/)
(ISO/IEC 21031:2024) requires one, because an SCI score is a rate: emissions per
functional unit. The totals in a GreenMetaData file are, therefore, not SCI scores.
