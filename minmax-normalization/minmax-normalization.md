# Implement Min-Max Normalization

A temperature reading of 20 degrees and a distance of 20 kilometers have very different meanings. Min-max normalization describes where each measurement falls between the smallest and largest observations of its kind.

## Position within a range

For a value $x$ in a group with minimum $a$ and maximum $b$, its distance above the minimum is $x-a$. Dividing by the full range $b-a$ expresses that distance as a fraction.

$$
x_{\mathrm{scaled}}=\frac{x-a}{b-a}
$$

For temperatures of 10, 15 and 30 degrees, the range is 20. The middle reading is 5 degrees above the minimum, so its scaled value is $5/20=0.25$. The three values become $[0,0.25,1]$.

## Which values belong together?

In a table with one observation per row, column-wise scaling gives each feature its own range. Temperature and distance then use separate scales. This corresponds to axis 0. With axis 1, the values in each row share a range instead. A one-dimensional list forms a single group.

## When a small difference would look large

Two readings of 5.00 and 5.01 would normally map to opposite ends of the scale. If the instrument cannot reliably distinguish differences that small, the transformation exaggerates noise.

This exercise uses $\varepsilon$ as a cutoff. A group whose range is **at most** $\varepsilon$ becomes all zeros. For $\varepsilon=0.02$, the two readings above both become zero. Other groups retain their own scales and use their full range as the denominator.

## Applying a fitted scale

A new reading of 35 on the original temperature scale would map to $1.25$. The interval from zero to one describes the data used to fit the scale. Later observations can fall outside it.