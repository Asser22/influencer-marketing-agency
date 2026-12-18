<img src="media/mark.svg" alt="" width="48">

# Influencer Marketing Agency
![Campaign planning illustration](media/cover.webp)

Plan creator deliverables and generate a Markdown campaign brief from a CSV file. The tool runs locally with Python 3.8 or later and uses only the standard library.

## Try a fictional campaign
```sh
python3 campaigns.py examples/campaigns.csv schedule --through 2027-01-31
python3 campaigns.py examples/campaigns.csv brief "Studio tour" > brief.md
```

## Use your own campaigns
Make a local CSV with one row per deliverable. Include `campaign`, `creator`, `brand`, `status`, `due` (YYYY-MM-DD) and `deliverable`. The schedule orders deadlines by date. The brief groups all deliverables with the selected campaign name. Keep real records under `local/`, which Git ignores.

[See the CSV schema and sample records](examples/campaigns.csv) · [Back up campaign tables](https://github.com/Asser22/ima-backups)

## Tests

Run `python3 -m unittest -v` from the repository root. The tests use temporary files and fictional examples.
