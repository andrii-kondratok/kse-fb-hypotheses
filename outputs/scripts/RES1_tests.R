# RES-1 Tests: number_and_consequence vs report_name_first
# Two outcomes: raw likes + likes_norm (rolling avg 180d)

library(dplyr)

df <- read.csv("D:/Posts analysis/outputs/classified/RES1_classified.csv",
               stringsAsFactors = FALSE, encoding = "UTF-8")

df$likes <- suppressWarnings(as.numeric(df$likes))
df <- df[!is.na(df$likes), ]

if (!"year" %in% names(df)) {
  df$year <- as.integer(substr(df$date, 1, 4))
}
df$year <- as.integer(df$year)
df <- df[!is.na(df$year), ]

# Rolling-average normalization (+-90-day window)
df$date_parsed <- as.Date(df$date)
df$rolling_avg_180d <- sapply(df$date_parsed, function(d) {
  in_window <- abs(as.numeric(df$date_parsed - d)) <= 90
  mean(df$likes[in_window], na.rm = TRUE)
})
df$likes_norm <- df$likes / df$rolling_avg_180d

# Assign groups
df$group <- NA_character_
df$group[df$classification == "number_and_consequence"] <- "number_and_consequence"
df$group[df$classification == "report_name_first"]      <- "report_name_first"

df_test <- df[!is.na(df$group), ]

cat("Group sizes:\n")
print(table(df_test$group))
cat("\nAll class sizes:\n")
print(table(df$classification))
cat("\n")

# Outlier cuts defined on raw likes
cuts <- list(
  list(label = "no_cut",        data = df_test),
  list(label = "top5_removed",  data = df_test %>%
         group_by(year) %>%
         filter(rank(-likes, ties.method = "min") / n() > 0.05) %>%
         ungroup()),
  list(label = "top10_removed", data = df_test %>%
         group_by(year) %>%
         filter(rank(-likes, ties.method = "min") / n() > 0.10) %>%
         ungroup())
)

run_mw <- function(data, label, outcome_col = "likes") {
  pos <- data[[outcome_col]][data$group == "number_and_consequence"]
  neg <- data[[outcome_col]][data$group == "report_name_first"]
  n1  <- length(pos)
  n2  <- length(neg)
  wt  <- wilcox.test(pos, neg, exact = FALSE)
  U1  <- as.numeric(wt$statistic)
  U2  <- n1 * n2 - U1
  rank_sum_pos <- U1 + n1 * (n1 + 1) / 2
  c(cut = label,
    n_number = n1, n_report = n2,
    rank_sum_number = round(rank_sum_pos, 0),
    U_number = round(U1, 0), U_report = round(U2, 0),
    P_superiority = round(U1 / (n1 * n2), 4),
    p_value = signif(wt$p.value, 4))
}

run_kw <- function(data, label, outcome_col = "likes") {
  formula_obj <- as.formula(paste(outcome_col, "~ factor(classification)"))
  kt <- kruskal.test(formula_obj, data = data)
  c(cut = label, chi_sq = round(kt$statistic, 3),
    df = kt$parameter, p_value = signif(kt$p.value, 4))
}

# OUTCOME 1: raw likes
mw_raw <- as.data.frame(
  do.call(rbind, lapply(cuts, function(x) run_mw(x$data, x$label, "likes"))),
  stringsAsFactors = FALSE)

cat("=== Mann-Whitney U (raw likes) ===\n\n")
print(mw_raw)

kw_raw <- as.data.frame(
  do.call(rbind, lapply(cuts, function(x) run_kw(x$data, x$label, "likes"))),
  stringsAsFactors = FALSE)

cat("\n=== Kruskal-Wallis (raw likes) ===\n\n")
print(kw_raw)

# OUTCOME 2: likes_norm
mw_norm <- as.data.frame(
  do.call(rbind, lapply(cuts, function(x) run_mw(x$data, x$label, "likes_norm"))),
  stringsAsFactors = FALSE)

cat("\n=== Mann-Whitney U (likes_norm = likes / rolling_avg_180d) ===\n\n")
print(mw_norm)

kw_norm <- as.data.frame(
  do.call(rbind, lapply(cuts, function(x) run_kw(x$data, x$label, "likes_norm"))),
  stringsAsFactors = FALSE)

cat("\n=== Kruskal-Wallis (likes_norm) ===\n\n")
print(kw_norm)

# Descriptive summary
class_summary <- df %>%
  group_by(classification) %>%
  summarise(
    n            = n(),
    median_likes = round(median(likes, na.rm = TRUE), 0),
    IQR_likes    = round(IQR(likes, na.rm = TRUE), 0),
    median_norm  = round(median(likes_norm, na.rm = TRUE), 3),
    IQR_norm     = round(IQR(likes_norm, na.rm = TRUE), 3),
    .groups = "drop") %>%
  arrange(desc(median_likes))

cat("\n=== Descriptive summary (all classes) ===\n")
print(class_summary)

out_dir <- "D:/Posts analysis/outputs/results"
dir.create(out_dir, showWarnings = FALSE, recursive = TRUE)
write.csv(mw_raw,        file.path(out_dir, "RES1_mw_raw_results.csv"),  row.names = FALSE)
write.csv(kw_raw,        file.path(out_dir, "RES1_kw_raw_results.csv"),  row.names = FALSE)
write.csv(mw_norm,       file.path(out_dir, "RES1_mw_norm_results.csv"), row.names = FALSE)
write.csv(kw_norm,       file.path(out_dir, "RES1_kw_norm_results.csv"), row.names = FALSE)
write.csv(class_summary, file.path(out_dir, "RES1_class_summary.csv"),   row.names = FALSE)
cat("\nSaved to outputs/results/\n")
