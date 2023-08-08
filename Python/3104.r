divisaoLonga <- function(A, B) {
  resto <- 0
  for (i in 1:nchar(A)) {
    resto <- (resto * 10 + as.integer(substr(A, i, i))) %% B
  }
  return(resto)
}

A <- trimws(readLines(n = 1))
B <- as.integer(trimws(readLines(n = 1)))

resto <- divisaoLonga(A, B)

print(resto)
#runtime error