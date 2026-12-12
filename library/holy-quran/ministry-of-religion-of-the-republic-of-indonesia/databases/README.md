# Quran database artifacts

[Dataset overview](../README.md) · [Release manifest](manifest.json)

## Compatibility and provenance

- SQLite database schema version: 2; projection version: 2; Android minimum API 24.
- SQL exports target MySQL 8.4 and PostgreSQL 16; import into a fresh empty database.
- Dataset ID (source-file SHA-256 manifest identity): `6a4ffce6ef8e9d524d16fd1152ef261e32e71c4993687ef01a7348ae6ee3075d`.
- Catalog SHA-256: `f5b265d629da98ff1bd161e7f294195772a998cda28996530234894dcb317dde`; generator: `contextual-runtime-v1` (`3e0aa076ccaa7b54a4f0fb53e80116f1feb938510d69aee83856c5085007d489`).
- SQLite artifact SHA-256: `49b6d7c9a8cccb7e5ac0f9cd10b1522acc2ceb03954d0e1cc647f2b690b8a735`; source README snapshot SHA-256: `befd69bf60807312fbb7003b45a83eee9770fb5bb08b2314cef06294a6484b1f`.
- Source files and their SHA-256 values are archived in `quran_source_records`; verify the release manifest against independently trusted values before publication.
- Technical validation (SQLite integrity, foreign keys and reproducible hashes) is not scholarly certification. Tajweed reference data is `reference-derived-noncertified`, not an endorsement by Kemenag or a substitute for a teacher.

## Schema ERD

```mermaid
erDiagram
    quran_ayahs {
        INTEGER surah_number
        INTEGER ayah_number
        INTEGER global_ordinal
        TEXT arabic
        TEXT arabic_sha256
        TEXT latin
        INTEGER page_number
        INTEGER raw_kemenag_juz
        INTEGER navigation_juz
        REAL quarter_hizb
        INTEGER manzil
        TEXT kitabah
        TEXT arabic_words_json
        INTEGER source_id
        TEXT updated_at
    }
    quran_dataset {
        INTEGER singleton
        INTEGER database_schema_version
        INTEGER projection_version
        TEXT dataset_id
        TEXT catalog_sha256
        TEXT generator_version
        TEXT generator_sha256
        TEXT compression_version
    }
    quran_footnotes {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT language
        TEXT text
    }
    quran_juzs {
        INTEGER juz_number
        INTEGER start_surah
        INTEGER start_ayah
        INTEGER end_surah
        INTEGER end_ayah
    }
    quran_search_rows {
        INTEGER global_ordinal
        INTEGER surah_number
        INTEGER ayah_number
        TEXT normalized_text
        TEXT source_file_sha256
    }
    quran_search_vector_results {
        INTEGER vector_id
        INTEGER result_rank
        INTEGER surah_number
        INTEGER ayah_number
        INTEGER relevance
    }
    quran_search_vectors {
        INTEGER vector_id
        TEXT query_text
        TEXT normalized_query
        TEXT language
        INTEGER result_limit
    }
    quran_source_records {
        TEXT relative_path
        TEXT source_sha256
        INTEGER uncompressed_size
        TEXT compression
        BLOB compressed_bytes
    }
    quran_surahs {
        INTEGER surah_number
        TEXT name_arabic
        TEXT name_latin
        TEXT transliteration
        TEXT translation_id
        INTEGER ayah_count
        INTEGER page_start
        TEXT classification
        TEXT source_metadata_json
    }
    quran_tafsirs {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT language
        TEXT source
        TEXT text
    }
    quran_tajweed_alternatives {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT occurrence_id
        INTEGER ordinal
        TEXT alternative_id
        TEXT contexts_json
        TEXT duration_counts_json
        TEXT evidence
    }
    quran_tajweed_citations {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT occurrence_id
        TEXT source_id
    }
    quran_tajweed_diagnostics {
        INTEGER surah_number
        INTEGER ayah_number
        INTEGER ordinal
        TEXT rule_id
        TEXT code
        INTEGER start_utf16
        TEXT detail
    }
    quran_tajweed_display_spans {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT mode
        INTEGER ordinal
        TEXT rule_id
        INTEGER start_utf16
        INTEGER end_utf16
        TEXT occurrence_ids_json
    }
    quran_tajweed_materializations {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT arabic_sha256
        TEXT envelope_json
        TEXT generator_version
        TEXT generator_sha256
        TEXT catalog_sha256
        TEXT status
    }
    quran_tajweed_mode_eligibility {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT mode
        INTEGER eligible
        TEXT state
        INTEGER span_count
    }
    quran_tajweed_occurrences {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT occurrence_id
        TEXT rule_id
        TEXT contexts_json
        TEXT citations_json
        TEXT evidence
    }
    quran_tajweed_references {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT occurrence_id
        INTEGER ordinal
        INTEGER referenced_surah
        INTEGER referenced_ayah
        TEXT text_sha256
        INTEGER context_only
    }
    quran_tajweed_rules {
        TEXT rule_id
        TEXT family
        TEXT display_role
        TEXT implementation_status
        TEXT rule_json
    }
    quran_tajweed_segments {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT occurrence_id
        INTEGER ordinal
        INTEGER referenced_surah
        INTEGER referenced_ayah
        TEXT text_sha256
        INTEGER start_utf16
        INTEGER end_utf16
    }
    quran_tajweed_sources {
        TEXT source_id
        TEXT url
        TEXT provenance
        TEXT source_json
    }
    quran_translations {
        INTEGER surah_number
        INTEGER ayah_number
        TEXT language
        TEXT text
    }
    quran_surahs ||--o{ quran_ayahs : references
    quran_translations ||--o{ quran_footnotes : references
    quran_ayahs ||--o{ quran_juzs : references
    quran_ayahs ||--o{ quran_search_rows : references
    quran_ayahs ||--o{ quran_search_vector_results : references
    quran_search_vectors ||--o{ quran_search_vector_results : references
    quran_ayahs ||--o{ quran_tafsirs : references
    quran_tajweed_occurrences ||--o{ quran_tajweed_alternatives : references
    quran_tajweed_occurrences ||--o{ quran_tajweed_citations : references
    quran_tajweed_sources ||--o{ quran_tajweed_citations : references
    quran_ayahs ||--o{ quran_tajweed_diagnostics : references
    quran_tajweed_rules ||--o{ quran_tajweed_diagnostics : references
    quran_ayahs ||--o{ quran_tajweed_display_spans : references
    quran_tajweed_rules ||--o{ quran_tajweed_display_spans : references
    quran_ayahs ||--o{ quran_tajweed_materializations : references
    quran_ayahs ||--o{ quran_tajweed_mode_eligibility : references
    quran_ayahs ||--o{ quran_tajweed_occurrences : references
    quran_tajweed_rules ||--o{ quran_tajweed_occurrences : references
    quran_ayahs ||--o{ quran_tajweed_references : references
    quran_tajweed_occurrences ||--o{ quran_tajweed_references : references
    quran_ayahs ||--o{ quran_tajweed_segments : references
    quran_tajweed_occurrences ||--o{ quran_tajweed_segments : references
    quran_ayahs ||--o{ quran_translations : references
```

## Tables, keys, relationships and indexes

Generated from SQLite `PRAGMA table_info`, `foreign_key_list`, `index_list` and `index_info`. SQLite rowid-backed integer primary keys have no separate index. Composite foreign keys are grouped by PRAGMA ID.

### `quran_ayahs`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL |
| `global_ordinal` | `INTEGER` | NOT NULL |
| `arabic` | `TEXT` | NOT NULL |
| `arabic_sha256` | `TEXT` | NOT NULL |
| `latin` | `TEXT` | — |
| `page_number` | `INTEGER` | — |
| `raw_kemenag_juz` | `INTEGER` | NOT NULL |
| `navigation_juz` | `INTEGER` | NOT NULL |
| `quarter_hizb` | `REAL` | — |
| `manzil` | `INTEGER` | — |
| `kitabah` | `TEXT` | — |
| `arabic_words_json` | `TEXT` | — |
| `source_id` | `INTEGER` | — |
| `updated_at` | `TEXT` | — |

Foreign keys:
- `(surah_number)` → `quran_surahs(surah_number)`

Indexes (including SQLite automatic indexes):
- `quran_ayahs_page_order`: (surah_number, ayah_number); non-unique; origin `c`
- `sqlite_autoindex_quran_ayahs_2`: (surah_number, ayah_number); UNIQUE; origin `pk`
- `sqlite_autoindex_quran_ayahs_1`: (global_ordinal); UNIQUE; origin `u`

### `quran_dataset`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `singleton` | `INTEGER` | PK #1 |
| `database_schema_version` | `INTEGER` | NOT NULL |
| `projection_version` | `INTEGER` | NOT NULL |
| `dataset_id` | `TEXT` | NOT NULL |
| `catalog_sha256` | `TEXT` | NOT NULL |
| `generator_version` | `TEXT` | NOT NULL |
| `generator_sha256` | `TEXT` | NOT NULL |
| `compression_version` | `TEXT` | NOT NULL |

Foreign keys:
- None

Indexes (including SQLite automatic indexes):
- None (an INTEGER PRIMARY KEY uses the rowid)

### `quran_footnotes`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `language` | `TEXT` | PK #3, NOT NULL, FK |
| `text` | `TEXT` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number, language)` → `quran_translations(surah_number, ayah_number, language)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_footnotes_1`: (surah_number, ayah_number, language); UNIQUE; origin `pk`

### `quran_juzs`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `juz_number` | `INTEGER` | PK #1 |
| `start_surah` | `INTEGER` | NOT NULL, FK |
| `start_ayah` | `INTEGER` | NOT NULL, FK |
| `end_surah` | `INTEGER` | NOT NULL, FK |
| `end_ayah` | `INTEGER` | NOT NULL, FK |

Foreign keys:
- `(end_surah, end_ayah)` → `quran_ayahs(surah_number, ayah_number)`
- `(start_surah, start_ayah)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- None (an INTEGER PRIMARY KEY uses the rowid)

### `quran_search_rows`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `global_ordinal` | `INTEGER` | PK #1 |
| `surah_number` | `INTEGER` | NOT NULL, FK |
| `ayah_number` | `INTEGER` | NOT NULL, FK |
| `normalized_text` | `TEXT` | NOT NULL |
| `source_file_sha256` | `TEXT` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_search_rows_1`: (surah_number, ayah_number); UNIQUE; origin `u`

### `quran_search_vector_results`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `vector_id` | `INTEGER` | PK #1, NOT NULL, FK |
| `result_rank` | `INTEGER` | PK #2, NOT NULL |
| `surah_number` | `INTEGER` | NOT NULL, FK |
| `ayah_number` | `INTEGER` | NOT NULL, FK |
| `relevance` | `INTEGER` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`
- `(vector_id)` → `quran_search_vectors(vector_id)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_search_vector_results_2`: (vector_id, surah_number, ayah_number); UNIQUE; origin `u`
- `sqlite_autoindex_quran_search_vector_results_1`: (vector_id, result_rank); UNIQUE; origin `pk`

### `quran_search_vectors`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `vector_id` | `INTEGER` | PK #1 |
| `query_text` | `TEXT` | NOT NULL |
| `normalized_query` | `TEXT` | NOT NULL |
| `language` | `TEXT` | NOT NULL |
| `result_limit` | `INTEGER` | NOT NULL |

Foreign keys:
- None

Indexes (including SQLite automatic indexes):
- None (an INTEGER PRIMARY KEY uses the rowid)

### `quran_source_records`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `relative_path` | `TEXT` | PK #1 |
| `source_sha256` | `TEXT` | NOT NULL |
| `uncompressed_size` | `INTEGER` | NOT NULL |
| `compression` | `TEXT` | NOT NULL |
| `compressed_bytes` | `BLOB` | NOT NULL |

Foreign keys:
- None

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_source_records_1`: (relative_path); UNIQUE; origin `pk`

### `quran_surahs`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1 |
| `name_arabic` | `TEXT` | NOT NULL |
| `name_latin` | `TEXT` | NOT NULL |
| `transliteration` | `TEXT` | NOT NULL |
| `translation_id` | `TEXT` | NOT NULL |
| `ayah_count` | `INTEGER` | NOT NULL |
| `page_start` | `INTEGER` | NOT NULL |
| `classification` | `TEXT` | NOT NULL |
| `source_metadata_json` | `TEXT` | NOT NULL |

Foreign keys:
- None

Indexes (including SQLite automatic indexes):
- None (an INTEGER PRIMARY KEY uses the rowid)

### `quran_tafsirs`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `language` | `TEXT` | PK #3, NOT NULL |
| `source` | `TEXT` | PK #4, NOT NULL |
| `text` | `TEXT` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tafsirs_1`: (surah_number, ayah_number, language, source); UNIQUE; origin `pk`

### `quran_tajweed_alternatives`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `occurrence_id` | `TEXT` | PK #3, NOT NULL, FK |
| `ordinal` | `INTEGER` | PK #4, NOT NULL |
| `alternative_id` | `TEXT` | NOT NULL |
| `contexts_json` | `TEXT` | NOT NULL |
| `duration_counts_json` | `TEXT` | NOT NULL |
| `evidence` | `TEXT` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number, occurrence_id)` → `quran_tajweed_occurrences(surah_number, ayah_number, occurrence_id)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_alternatives_1`: (surah_number, ayah_number, occurrence_id, ordinal); UNIQUE; origin `pk`

### `quran_tajweed_citations`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `occurrence_id` | `TEXT` | PK #3, NOT NULL, FK |
| `source_id` | `TEXT` | PK #4, NOT NULL, FK |

Foreign keys:
- `(source_id)` → `quran_tajweed_sources(source_id)`
- `(surah_number, ayah_number, occurrence_id)` → `quran_tajweed_occurrences(surah_number, ayah_number, occurrence_id)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_citations_1`: (surah_number, ayah_number, occurrence_id, source_id); UNIQUE; origin `pk`

### `quran_tajweed_diagnostics`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `ordinal` | `INTEGER` | PK #3, NOT NULL |
| `rule_id` | `TEXT` | NOT NULL, FK |
| `code` | `TEXT` | NOT NULL |
| `start_utf16` | `INTEGER` | — |
| `detail` | `TEXT` | NOT NULL |

Foreign keys:
- `(rule_id)` → `quran_tajweed_rules(rule_id)`
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_diagnostics_1`: (surah_number, ayah_number, ordinal); UNIQUE; origin `pk`

### `quran_tajweed_display_spans`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `mode` | `TEXT` | PK #3, NOT NULL |
| `ordinal` | `INTEGER` | PK #4, NOT NULL |
| `rule_id` | `TEXT` | NOT NULL, FK |
| `start_utf16` | `INTEGER` | NOT NULL |
| `end_utf16` | `INTEGER` | NOT NULL |
| `occurrence_ids_json` | `TEXT` | NOT NULL |

Foreign keys:
- `(rule_id)` → `quran_tajweed_rules(rule_id)`
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_display_spans_1`: (surah_number, ayah_number, mode, ordinal); UNIQUE; origin `pk`

### `quran_tajweed_materializations`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `arabic_sha256` | `TEXT` | NOT NULL |
| `envelope_json` | `TEXT` | NOT NULL |
| `generator_version` | `TEXT` | NOT NULL |
| `generator_sha256` | `TEXT` | NOT NULL |
| `catalog_sha256` | `TEXT` | NOT NULL |
| `status` | `TEXT` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_materializations_1`: (surah_number, ayah_number); UNIQUE; origin `pk`

### `quran_tajweed_mode_eligibility`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `mode` | `TEXT` | PK #3, NOT NULL |
| `eligible` | `INTEGER` | NOT NULL |
| `state` | `TEXT` | NOT NULL |
| `span_count` | `INTEGER` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_mode_eligibility_1`: (surah_number, ayah_number, mode); UNIQUE; origin `pk`

### `quran_tajweed_occurrences`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `occurrence_id` | `TEXT` | PK #3, NOT NULL |
| `rule_id` | `TEXT` | NOT NULL, FK |
| `contexts_json` | `TEXT` | NOT NULL |
| `citations_json` | `TEXT` | NOT NULL |
| `evidence` | `TEXT` | NOT NULL |

Foreign keys:
- `(rule_id)` → `quran_tajweed_rules(rule_id)`
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `quran_tajweed_occurrences_owner`: (surah_number, ayah_number, rule_id); non-unique; origin `c`
- `sqlite_autoindex_quran_tajweed_occurrences_1`: (surah_number, ayah_number, occurrence_id); UNIQUE; origin `pk`

### `quran_tajweed_references`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `occurrence_id` | `TEXT` | PK #3, NOT NULL, FK |
| `ordinal` | `INTEGER` | PK #4, NOT NULL |
| `referenced_surah` | `INTEGER` | NOT NULL, FK |
| `referenced_ayah` | `INTEGER` | NOT NULL, FK |
| `text_sha256` | `TEXT` | NOT NULL |
| `context_only` | `INTEGER` | NOT NULL |

Foreign keys:
- `(referenced_surah, referenced_ayah)` → `quran_ayahs(surah_number, ayah_number)`
- `(surah_number, ayah_number, occurrence_id)` → `quran_tajweed_occurrences(surah_number, ayah_number, occurrence_id)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_references_1`: (surah_number, ayah_number, occurrence_id, ordinal); UNIQUE; origin `pk`

### `quran_tajweed_rules`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `rule_id` | `TEXT` | PK #1 |
| `family` | `TEXT` | NOT NULL |
| `display_role` | `TEXT` | NOT NULL |
| `implementation_status` | `TEXT` | NOT NULL |
| `rule_json` | `TEXT` | NOT NULL |

Foreign keys:
- None

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_rules_1`: (rule_id); UNIQUE; origin `pk`

### `quran_tajweed_segments`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `occurrence_id` | `TEXT` | PK #3, NOT NULL, FK |
| `ordinal` | `INTEGER` | PK #4, NOT NULL |
| `referenced_surah` | `INTEGER` | NOT NULL, FK |
| `referenced_ayah` | `INTEGER` | NOT NULL, FK |
| `text_sha256` | `TEXT` | NOT NULL |
| `start_utf16` | `INTEGER` | NOT NULL |
| `end_utf16` | `INTEGER` | NOT NULL |

Foreign keys:
- `(referenced_surah, referenced_ayah)` → `quran_ayahs(surah_number, ayah_number)`
- `(surah_number, ayah_number, occurrence_id)` → `quran_tajweed_occurrences(surah_number, ayah_number, occurrence_id)`

Indexes (including SQLite automatic indexes):
- `quran_tajweed_segments_reference`: (referenced_surah, referenced_ayah); non-unique; origin `c`
- `sqlite_autoindex_quran_tajweed_segments_1`: (surah_number, ayah_number, occurrence_id, ordinal); UNIQUE; origin `pk`

### `quran_tajweed_sources`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `source_id` | `TEXT` | PK #1 |
| `url` | `TEXT` | NOT NULL |
| `provenance` | `TEXT` | NOT NULL |
| `source_json` | `TEXT` | NOT NULL |

Foreign keys:
- None

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_tajweed_sources_1`: (source_id); UNIQUE; origin `pk`

### `quran_translations`

| Column | SQLite type | Constraints |
| --- | --- | --- |
| `surah_number` | `INTEGER` | PK #1, NOT NULL, FK |
| `ayah_number` | `INTEGER` | PK #2, NOT NULL, FK |
| `language` | `TEXT` | PK #3, NOT NULL |
| `text` | `TEXT` | NOT NULL |

Foreign keys:
- `(surah_number, ayah_number)` → `quran_ayahs(surah_number, ayah_number)`

Indexes (including SQLite automatic indexes):
- `sqlite_autoindex_quran_translations_1`: (surah_number, ayah_number, language); UNIQUE; origin `pk`

## Portable imports

From this dataset directory, after creating an empty database and import user with appropriate permissions:

```sh
sqlite3 databases/sqlite/quran.db 'PRAGMA integrity_check; PRAGMA foreign_key_check;'
mysql --host=localhost --user=quran_import --password quran_db < databases/mysql/quran.sql
psql --host=localhost --username=quran_import --dbname=quran_db --set=ON_ERROR_STOP=1 --file=databases/postgresql/quran.sql
```

Create an empty database and import user with appropriate permissions first; the clients prompt for credentials. Never import into an existing populated schema. The SQL exports are generated from the same SQLite artifact.

## SQLite indexed reading examples

Run each block against `databases/sqlite/quran.db` with `sqlite3` or a SQLite client. Page and single-ayah reads use `(surah_number, ayah_number)` and the translation composite key; cold detail reads are separate.

### Indexed page (bounded verses and translation)

```sql
SELECT a.surah_number, a.ayah_number, a.global_ordinal, a.arabic, a.arabic_sha256,
       a.latin, a.page_number, a.raw_kemenag_juz, a.navigation_juz,
       t.text AS translation
FROM quran_ayahs AS a
LEFT JOIN quran_translations AS t
  ON t.surah_number = a.surah_number AND t.ayah_number = a.ayah_number AND t.language = 'id'
WHERE a.surah_number = 1 AND a.ayah_number >= 1 AND a.ayah_number <= 7
ORDER BY a.ayah_number
LIMIT 7;
```

### Single ayah (same indexed page path)

```sql
SELECT a.surah_number, a.ayah_number, a.global_ordinal, a.arabic, a.arabic_sha256,
       a.latin, a.page_number, a.raw_kemenag_juz, a.navigation_juz,
       t.text AS translation
FROM quran_ayahs AS a
LEFT JOIN quran_translations AS t
  ON t.surah_number = a.surah_number AND t.ayah_number = a.ayah_number AND t.language = 'id'
WHERE a.surah_number = 1 AND a.ayah_number >= 1 AND a.ayah_number <= 1
ORDER BY a.ayah_number
LIMIT 1;
```

### Tajweed display spans for a page

```sql
SELECT surah_number, ayah_number, mode, ordinal, rule_id,
       start_utf16, end_utf16, occurrence_ids_json
FROM quran_tajweed_display_spans
WHERE surah_number = 1 AND ayah_number >= 1 AND ayah_number <= 7 AND mode = 'basicReference'
ORDER BY ayah_number, ordinal;
```

### Cold tajweed detail

```sql
SELECT m.envelope_json, m.generator_version, m.generator_sha256, m.catalog_sha256,
       m.status, a.arabic_sha256
FROM quran_tajweed_materializations AS m
JOIN quran_ayahs AS a USING (surah_number, ayah_number)
WHERE m.surah_number = 1 AND m.ayah_number = 1;
```

### Tajweed occurrences and rules

```sql
SELECT o.occurrence_id, o.rule_id, o.contexts_json, o.citations_json, o.evidence,
       r.rule_json
FROM quran_tajweed_occurrences AS o
JOIN quran_tajweed_rules AS r USING (rule_id)
WHERE o.surah_number = 1 AND o.ayah_number = 1
ORDER BY o.occurrence_id;
```

### Tafsir

```sql
SELECT language, source, text FROM quran_tafsirs
WHERE surah_number = 1 AND ayah_number = 1 ORDER BY language, source;
```

### Footnotes

```sql
SELECT language, text FROM quran_footnotes
WHERE surah_number = 1 AND ayah_number = 1 ORDER BY language;
```

### Translation by coordinate

```sql
SELECT language, text FROM quran_translations WHERE surah_number = 1 AND ayah_number = 1 AND language = 'id';
```

## Reproduce and validate

The generator lives in the MuslimKit repository (`scripts/quran_database.py`, `scripts/quran_database_sql_export.py`, `scripts/quran_database_manifest.py`, `scripts/quran_database_docs.py`). Build from the exact 117 source files with the pinned semantic/search exports and reconciliation, then reimport both SQL exports into fresh MySQL 8.4 and PostgreSQL 16 databases. Run `scripts/quran_database_cross_engine_audit.py` and compare this manifest's artifact and source hashes against independent release pins. Publication requires staged journal recovery and an exact confirmed dataset root; do not directly replace or regenerate canonical JSON. The dataset README is read-only input during documentation generation.
