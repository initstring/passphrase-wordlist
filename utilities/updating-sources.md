# Notes on updating sources

Sure, this should be a CI job. But hey, it's a start.

Some of the source files get regular updates. Below is a guide to obtaining those, preparing them for cleaning, actually cleaning, and then merging into the existing list.

## IMDB titles

```
curl https://datasets.imdbws.com/title.basics.tsv.gz \
    | gunzip \
    | awk -F '\t' '{print $3}' \
    > ./imdb-titles-$(date +%Y-%m-%d).txt
```

## Wikipedia article titles & category names

```
curl https://dumps.wikimedia.org/enwiki/latest/enwiki-latest-pages-articles-multistream-index.txt.bz2 \
    | bzip2 \
    | cut -d: -f 3 \
    > ./wikipedia-$(date +%Y-%m-%d).txt
```

## Wiktionary titles

```
curl https://dumps.wikimedia.org/enwiktionary/latest/enwiktionary-latest-all-titles.gz \
    | gunzip \
    | awk -F '\t' '{print $2}' \
    > ./wiktionary-$(date +%Y-%m-%d).txt
```

## Urban Dictionary

```
git clone https://github.com/initstring/urban-dictionary-word-list
cd urban-dictionary-word-list
touch urban-dictionary-$(date +%Y-%m-%d).txt
python3 ./main.py --out urban-dictionary-$(date +%Y-%m-%d).txt
```

## Know Your Meme

```
python3 utilities/kym_scrape.py > know-your-meme-$(date +%Y-%m-%d).txt
```

## Global POI dataset

```
wget http://download.geonames.org/export/dump/allCountries.zip
unzip -p ./allCountries.zip allCountries.txt \
    | awk -F '\t' '{print $3}' \
    > ./global-poi-$(date +%Y-%m-%d).txt
rm allCountries.zip
```

## Billboard charts

```
git clone https://github.com/initstring/umdmusic-downloader
cd umdmusic-downloader
pip3 install -r ./requirements.txt
python3 ./downloader.py
cat ./us_billboard.psv | cut -d "|" -f 5 > ./billboard-titles-$(date +%Y-%m-%d).txt
cat ./us_billboard.psv | cut -d "|" -f 6 | sed "s/ featuring /\n/g" > ./billboard-artists-$(date +%Y-%m-%d).txt
rm ./us_billboard.psv
```

## Combining

With all raw files in the same folder:

```
cat ./*.txt | sort -u > raw.txt
python3 ./cleanup.py raw.txt passphrases.txt
```

If you generate a new version and want to compare what's new you can use a command like:

```
sort new.txt old.txt | uniq -u
```
