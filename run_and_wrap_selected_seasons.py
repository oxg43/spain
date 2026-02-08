"""
Run selected seasons sequentially with 8 workers and wrap results into single CSV
Usage: python run_and_wrap_selected_seasons.py
"""

from multi_season_scraper import scrape_season
import csv
import os

# User-requested seasons (exact list from the message)
SEASONS = [
    "2008-2009",
    "2009-2010",
    "2010-2011",
    "2011-2012",
    "2013-2014",
    "2014-2015",
    "2015-2016",
    "2016-2017",
    "2017-2018",
    "2018-2019",
    "2019-2020",
]

LEAGUE_NAME = "Segunda Division B Group 2"
URL_PATTERN = "segunda-division-b-group-2"
NUM_WORKERS = 8

# Columns the user said are important
WRAP_FIELDS = [
    'League','Season','URL','Home','Away','Date','Final_Result','HT_Result',
    '1X2_Close_1','1X2_Close_X','1X2_Close_2','1X2_Open_1','1X2_Open_X','1X2_Open_2'
]

WRAPPED_OUTPUT = "segunda_division_b_group2_2008-2020_wrapped.csv"


def wrap_csvs(seasons, output_file):
    # Write header once
    with open(output_file, 'w', newline='', encoding='utf-8') as fout:
        writer = csv.DictWriter(fout, fieldnames=WRAP_FIELDS, extrasaction='ignore')
        writer.writeheader()

        total = 0
        for season in seasons:
            fname = f"{URL_PATTERN}_{season}.csv"
            if not os.path.exists(fname):
                print(f"Warning: {fname} not found, skipping")
                continue

            with open(fname, 'r', encoding='utf-8') as fin:
                reader = csv.DictReader(fin)
                for row in reader:
                    out = {k: row.get(k, '') for k in WRAP_FIELDS}
                    writer.writerow(out)
                    total += 1

        print(f"Wrapped {total} rows to {output_file}")


if __name__ == '__main__':
    # Run each season sequentially and save CSVs
    for season in SEASONS:
        print(f"\n== Running season: {season} ==")
        scrape_season(season, LEAGUE_NAME, URL_PATTERN, num_workers=NUM_WORKERS)

    # Now wrap them
    print('\n== Wrapping CSVs ==')
    wrap_csvs(SEASONS, WRAPPED_OUTPUT)
    print('Done.')
