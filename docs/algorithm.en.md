# Intelligent Ranking Algorithms

## ۱. Text Preprocessing

### Normalization
- Arabic to Persian number conversion
- Character unification (ک/ك، ی/ي)
- Extra whitespace removal

### Tokenization
- Word separation
- Duplicate removal
- Noise filtering

## ۲. Feature Extraction

### TF-IDF Vectorization

TF-IDF(t,d) = TF(t,d) × IDF(t)


### Parameters
- **max_features**: ۱۰۰۰
- **ngram_range**: (۱, ۲)
- **stop_words**: Persian stop words list

## ۳. Similarity Calculation

### Cosine Similarity

Cosine_Similarity(A,B) = (A · B) / (||A|| × ||B||)


## ۴. Skill Score

### Bilingual Search
- Simultaneous Persian and English search
- Partial matching

### Calculation


## ۴. Skill Score

### Bilingual Search
- Simultaneous Persian and English search
- Partial matching

### Calculation

Skill_Score = min(2 × matched_count / total_keywords, 1.0)


## ۵. Final Score

### Weighted Combination

Final_Score = 0.6 × Similarity_Score + 0.4 × Skill_Score


## ۶. Smart Filters

### Province Filter
- Extract province from location text
- Compare with selected filter

### Gender Filter
- Detect gender from applicant page
- Match with filter

### Work History Filter
- Detect existence of work history
- Compare with filter

### Education Filter
- Extract education field
- Match with allowed list