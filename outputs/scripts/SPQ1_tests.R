# SPQ-1 Tests: single_thesis vs format_or_participant_first vs diplomatic_or_vague
# Main test is 3-way (per CLASSIFICATION_LESSONS.md): KW across all three + pairwise MW.
# announcement and other are excluded from main test (include_in_main_test = FALSE).
# Two outcomes: raw likes + likes_norm (rolling avg 180d)

library(dplyr)

df <- read.csv("D:/Posts analysis/outputs/classified/SPQ1_classified.csv",
               stringsAsFactors = FALSE)

df$likes <- suppressWarnings(as.numeric(df$likes))
df <- df[!is.na(df$likes), ]

if (!"year" %in% names(df)) df$year <- as.integer(substr(df$date, 1, 4))
df$year <- as.integer(df$year)
df <- df[!is.na(df$year), ]

df$date_parsed <- as.Date(substr(df$date, 1, 10))
df$rolling_avg_180d <- sapply(df$date_parsed, function(d) {
  in_window <- abs(as.numeric(df$date_parsed - d)) <= 90
  mean(df$likes[in_window], na.rm = TRUE)
})
df$likes_norm <- df$likes / df$rolling_avg_180d

main_classes <- c("single_thesis", "format_or_participant_first", "diplomatic_or_vague")
df_test <- df[df$classification %in% main_classes, ]
df_test$classification <- factor(df_test$classification, levels = main_classes)

cat("Group sizes (main test):\n"); print(table(df_test$classification))
cat("\nAll classification sizes:\n"); print(table(df$classification)); cat("\n")

cuts <- list(
  list(label="no_cut", data=df_test),
  list(label="top5_removed", data=df_test %>%
         group_by(year) %>% filter(rank(-likes, ties.method="min")/n() > 0.05) %>% ungroup()),
  list(label="top10_removed", data=df_test %>%
         group_by(year) %>% filter(rank(-likes, ties.method="min")/n() > 0.10) %>% ungroup())
)

run_mw <- function(data, label, group_pos, group_neg, outcome_col="likes") {
  pos <- data[[outcome_col]][data$classification == group_pos]
  neg <- data[[outcome_col]][data$classification == group_neg]
  n1 <- length(pos); n2 <- length(neg)
  wt <- wilcox.test(pos, neg, exact = FALSE)
  U1 <- as.numeric(wt$statistic); U2 <- n1*n2 - U1
  c(cut=label, pair=paste0(group_pos, "_vs_", group_neg),
    n_pos=n1, n_neg=n2,
    rank_sum_pos=round(U1+n1*(n1+1)/2, 0),
    U_pos=round(U1,0), U_neg=round(U2,0),
    P_superiority=round(U1/(n1*n2), 4), p_value=signif(wt$p.value, 4))
}

run_kw <- function(data, label, outcome_col="likes") {
  kt <- kruskal.test(as.formula(paste(outcome_col, "~ classification")), data=data)
  c(cut=label, chi_sq=round(kt$statistic,3), df=kt$parameter, p_value=signif(kt$p.value,4))
}

pairs <- list(
  c("single_thesis", "format_or_participant_first"),
  c("single_thesis", "diplomatic_or_vague"),
  c("format_or_participant_first", "diplomatic_or_vague")
)

run_all_mw <- function(outcome_col) {
  rows <- list()
  for (cut in cuts) {
    for (p in pairs) {
      rows[[length(rows)+1]] <- run_mw(cut$data, cut$label, p[1], p[2], outcome_col)
    }
  }
  as.data.frame(do.call(rbind, rows), stringsAsFactors=FALSE)
}

mw_raw  <- run_all_mw("likes")
mw_norm <- run_all_mw("likes_norm")
kw_raw  <- as.data.frame(do.call(rbind, lapply(cuts, function(x) run_kw(x$data, x$label, "likes"))),       stringsAsFactors=FALSE)
kw_norm <- as.data.frame(do.call(rbind, lapply(cuts, function(x) run_kw(x$data, x$label, "likes_norm"))), stringsAsFactors=FALSE)

cat("=== Mann-Whitney U pairwise (raw likes) ===\n"); print(mw_raw)
cat("\n=== Kruskal-Wallis 3-way (raw likes) ===\n"); print(kw_raw)
cat("\n=== Mann-Whitney U pairwise (likes_norm) ===\n"); print(mw_norm)
cat("\n=== Kruskal-Wallis 3-way (likes_norm) ===\n"); print(kw_norm)

class_summary <- df_test %>% group_by(classification) %>%
  summarise(n=n(), median_likes=round(median(likes,na.rm=TRUE),0),
            IQR_likes=round(IQR(likes,na.rm=TRUE),0),
            median_norm=round(median(likes_norm,na.rm=TRUE),3),
            IQR_norm=round(IQR(likes_norm,na.rm=TRUE),3), .groups="drop") %>%
  arrange(desc(median_likes))
cat("\n=== Descriptive summary ===\n"); print(class_summary)

out <- "D:/Posts analysis/outputs/results"
dir.create(out, showWarnings=FALSE, recursive=TRUE)
write.csv(mw_raw,        file.path(out,"SPQ1_mw_raw_results.csv"),  row.names=FALSE)
write.csv(kw_raw,        file.path(out,"SPQ1_kw_raw_results.csv"),  row.names=FALSE)
write.csv(mw_norm,       file.path(out,"SPQ1_mw_norm_results.csv"), row.names=FALSE)
write.csv(kw_norm,       file.path(out,"SPQ1_kw_norm_results.csv"), row.names=FALSE)
write.csv(class_summary, file.path(out,"SPQ1_class_summary.csv"),   row.names=FALSE)
cat("\nSaved.\n")
