library(survival)

df <- read.csv("data/clinical_master.csv")
df$ARM <- factor(df$ARM, levels = c("Placebo", "Drug_A"))

# 1. Kaplan-Meier Survival Fit
km_fit <- survfit(Surv(AVAL, EVENT) ~ ARM, data = df)
print(km_fit)

# 2. Log-Rank Hypothesis Test
logrank_test <- survdiff(Surv(AVAL, EVENT) ~ ARM, data = df)
p_val <- 1 - pchisq(logrank_test$chisq, length(logrank_test$n) - 1)
cat(sprintf("\nLog-Rank Test Chi-Square: %.2f | p-value: %.6f\n", logrank_test$chisq, p_val))

# 3. Multivariable Cox Proportional Hazards Model (Hazard Ratios & 95% CI)
cox_model <- coxph(Surv(AVAL, EVENT) ~ ARM + AGE + SEX + ECOG + BIOMARKER, data = df)
print(summary(cox_model))

# 4. Proportional Hazards Assumption Check (Schoenfeld Residuals)
ph_test <- cox.zph(cox_model)
print(ph_test)

# 5. Export High-Resolution Kaplan-Meier Curve
png("docs/km_overall_survival.png", width = 1000, height = 650, res = 130)
plot(
  km_fit,
  col = c("#D9534F", "#1F4E79"),
  lwd = 3,
  xlab = "Time Since Randomization (Months)",
  ylab = "Overall Survival Probability S(t)",
  main = "Phase III Clinical Trial: Overall Survival (Drug A vs. Placebo)",
  mark.time = TRUE
)
legend(
  "bottomleft",
  legend = c("Placebo (Control)", "Drug A (Treatment)"),
  col = c("#D9534F", "#1F4E79"),
  lwd = 3,
  bty = "n"
)
text(6, 0.25, sprintf("Log-Rank p = %.4e\nDrug A HR = %.2f", p_val, exp(coef(cox_model)["ARMDrug_A"])), adj = 0, font = 2)
dev.off()
cat("Saved Kaplan-Meier plot to docs/km_overall_survival.png\n")
