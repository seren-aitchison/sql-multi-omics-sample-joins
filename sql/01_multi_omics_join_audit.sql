SELECT
s.sample_id,
s.batch_id,
CASE WHEN r.sample_id IS NOT NULL THEN 1 ELSE 0 END AS has_rna,
CASE WHEN p.sample_id IS NOT NULL THEN 1 ELSE 0 END AS has_prot,
CASE
WHEN r.sample_id IS NOT NULL AND p.sample_id IS NOT NULL THEN 'Complete_Pair'
WHEN r.sample_id IS NOT NULL THEN 'RNA_Only'
WHEN p.sample_id IS NOT NULL THEN 'PROT_Only'
ELSE 'Missing_Both'
END AS pair_completeness
FROM samples_master s
LEFT JOIN rna_assay r ON s.sample_id = r.sample_id
LEFT JOIN prot_assay p ON s.sample_id = p.sample_id
ORDER BY s.sample_id;
