"""Assess whether held-family reporting gains and estimated factor spaces persist."""
import argparse
from itertools import combinations
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.linalg import orthogonal_procrustes, subspace_angles

HERE = Path(__file__).resolve().parent


def factor_spaces(loadings):
    spaces = {}
    rows = []
    axes = []
    for rank, rank_rows in loadings.groupby('rank'):
        fits = {
            fold: part.pivot(index='indicator', columns='axis', values='loading').sort_index()
            for fold, part in rank_rows.groupby('fold')
        }
        for first, second in combinations(fits, 2):
            angles = np.degrees(subspace_angles(fits[first].to_numpy(), fits[second].to_numpy()))
            rows.append({'rank': rank, 'fold_a': first, 'fold_b': second, 'max_angle_deg': angles.max(),
                         'mean_angle_deg': angles.mean()})
        ref = fits[0].to_numpy()
        # This rotation is a post-fit diagnostic only. It does not affect predictions.
        aligned = []
        for fold, fit in fits.items():
            original = fit.to_numpy()
            rotation, _ = orthogonal_procrustes(original, ref)
            values = original @ rotation
            aligned.append(values)
            for index, indicator in enumerate(fit.index):
                for axis, loading in enumerate(values[index], start=1):
                    axes.append({'rank': rank, 'reference_fold': 0, 'fold': fold, 'axis': axis,
                                 'indicator': indicator, 'aligned_loading': loading})
        average = np.mean(aligned, axis=0)
        spaces[int(rank)] = {
            'average_loading_magnitude': [
                dict(zip(fits[0].index, values)) for values in np.abs(average).T
            ]
        }
    return pd.DataFrame(rows), pd.DataFrame(axes), spaces


def paired_loss(predictions):
    predictions['loss'] = -(predictions.reported * np.log(predictions.probability)
                            + (1 - predictions.reported) * np.log1p(-predictions.probability))
    wide = predictions.pivot(
        index=['family', 'doc_id', 'indicator', 'mask_seed'], columns='model', values='loss'
    )
    if wide.isna().any().any():
        raise ValueError('Every held observation needs exactly one loss per model.')
    gain = pd.DataFrame({name: wide.metadata - wide[name] for name in wide if name != 'metadata'})
    gain['fa2_over_fa1'] = wide.fa1 - wide.fa2
    gain['fa3_over_fa2'] = wide.fa2 - wide.fa3
    return gain


def bootstrap_family(values, draws):
    # Each source family receives one vote regardless of articles or masks.
    by_family = values.groupby('family').mean()
    data = by_family.to_numpy()
    if len(data) < 2:
        raise ValueError('A source-family comparison needs at least two groups.')
    sample = np.random.default_rng(24987).integers(len(data), size=(draws, len(data)))
    interval = np.quantile(data[sample].mean(axis=1), [0.025, 0.975], axis=0)
    rows = {}
    for index, model in enumerate(by_family.columns):
        series = data[:, index]
        rows[model] = {
            'families': len(data), 'original_mask_positions': len(values),
            'family_equal_gain': float(series.mean()),
            'gain_95pct_fixed_fit_reweighting_interval': interval[:, index].tolist(),
            'families_improve': int((series > 1e-12).sum()),
            'families_worsen': int((series < -1e-12).sum()),
        }
    return rows, by_family


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    loadings = pd.read_csv(HERE / 'initial/loadings.csv')
    predictions = pd.read_csv(HERE / 'initial/predictions.csv')
    angles, axes, spaces = factor_spaces(loadings)
    loss = paired_loss(predictions)
    draws = 4000
    overall, by_family = bootstrap_family(loss, draws)
    per_indicator = {
        indicator: bootstrap_family(part, draws)[0]
        for indicator, part in loss.groupby('indicator')
    }
    result = {'overall': overall, 'by_indicator': per_indicator,
              'max_angle_deg_by_rank': angles.groupby('rank').max_angle_deg.max().to_dict(),
              'angle_median_deg_by_rank': angles.groupby('rank').max_angle_deg.median().to_dict(),
              'aligned_factor_spaces': spaces, 'bootstrap_draws': draws}
    angles.to_csv(args.output / 'fold_angles.csv', index=False)
    axes.to_csv(args.output / 'aligned_loadings.csv', index=False)
    by_family.to_csv(args.output / 'family_equal_deltas.csv')
    (args.output / 'summary.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'overall': overall, 'angle_median': result['angle_median_deg_by_rank']}, indent=2))


if __name__ == '__main__':
    main()
