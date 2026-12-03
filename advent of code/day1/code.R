library(dplyr)

top3 <- as.numeric(names(sort(table(day1), decreasing = FALSE))[1:3])
top3
prod(top3)
