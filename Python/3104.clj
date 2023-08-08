(defn divisao-longa [A B]
  (let [digits (map #(Character/getNumericValue %) (seq A))]
    (reduce #(mod (+ (* %1 10) %2) B) 0 digits)))

(defn -main []
  (let [A (read-line)
        B (Integer/parseInt (read-line))]
    (println (divisao-longa A B))))
/*ta errado*/