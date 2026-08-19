# Databricks notebook source
# MAGIC %md
# MAGIC # Analysis: Black American Suspicious Deaths (2020-2026)
# MAGIC ## Examining Patterns, Transparency, and Accountability
# MAGIC 
# MAGIC ---
# MAGIC 
# MAGIC ### Report Overview
# MAGIC 
# MAGIC This analysis examines **27 verified cases** of Black Americans found deceased in circumstances officially ruled as suicide by hanging, spanning from 2020 through August 2026. The analysis focuses on:
# MAGIC 
# MAGIC * **Temporal Trends**: Rising case frequency and surge patterns
# MAGIC * **Investigation Quality**: Oversight, transparency, and family confidence
# MAGIC * **Evidence Availability**: Surveillance footage and documentation access
# MAGIC * **Geographic Patterns**: Regional and state-level distributions
# MAGIC 
# MAGIC ### Data Sources
# MAGIC 
# MAGIC * **Detailed Cases Dataset**: 27 verified cases with comprehensive investigation details
# MAGIC * **Year Summary Dataset**: Temporal aggregations and projections
# MAGIC * **Analysis Date**: August 17, 2026
# MAGIC 
# MAGIC ---

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC 
# MAGIC ## Introduction: A Disturbing Pattern Demands Scrutiny
# MAGIC 
# MAGIC Between 2020 and August 2026, **27 Black Americans** were found deceased in circumstances officially ruled as suicide by hanging. While each case was individually categorized as self-inflicted death, a systematic analysis of these cases reveals patterns that raise profound questions about the nature of these deaths and the integrity of the investigations that concluded them.
# MAGIC 
# MAGIC This is not an analysis driven by speculation or anecdote. It is a data-driven examination of verified cases...

# COMMAND ----------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for better visualizations
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (14, 8)

# Load the datasets
detailed_cases = pd.read_csv('data/black_hanging_cases_2020_to_2026_verified_strict.csv')
year_summary = pd.read_csv('data/black_hanging_cases_2020_to_2026_year_summary.csv')

print(f"Total verified cases: {len(detailed_cases)}")
print(f"\nDataset columns:")
print(detailed_cases.columns.tolist())
print(f"\nFirst few cases:")
display(detailed_cases.head())

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC 
# MAGIC # Part 1: Temporal Analysis
# MAGIC ## Rising Frequency and Alarming Patterns
# MAGIC 
# MAGIC This section examines how case frequency has changed over time, revealing a **63.6% increase** in average annual cases when comparing the early period (2020-2023) to the recent period (2024-2025).
# MAGIC 
# MAGIC **Key Finding**: 2026 is projected to be the highest year on record with an estimated 11.16 cases annualized from partial-year data.

# COMMAND ----------

# Analyze the trend over time
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. Cases per year with projection
ax1 = axes[0, 0]
year_summary_plot = year_summary.copy()
# Use projection for 2026
year_summary_plot.loc[year_summary_plot['year'] == 2026, 'display_count'] = year_summary_plot.loc[year_summary_plot['year'] == 2026, 'simple_annualized_projection_if_partial']
year_summary_plot.loc[year_summary_plot['year'] != 2026, 'display_count'] = year_summary_plot.loc[year_summary_plot['year'] != 2026, 'case_count']

ax1.plot(year_summary_plot['year'], year_summary_plot['display_count'], 
         marker='o', linewidth=3, markersize=10, color='#E63946', label='Cases per Year')
ax1.fill_between(year_summary_plot['year'], year_summary_plot['display_count'], alpha=0.3, color='#E63946')
ax1.set_xlabel('Year', fontsize=14, fontweight='bold')
ax1.set_ylabel('Number of Cases', fontsize=14, fontweight='bold')
ax1.set_title('Cases Per Year (2026 Projected)', fontsize=16, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=12)

for i, row in year_summary_plot.iterrows():
    label = f"{row['display_count']:.1f}*" if row['year'] == 2026 else f"{int(row['display_count'])}"
    ax1.text(row['year'], row['display_count'] + 0.3, label, ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('temporal_trends.png', dpi=300, bbox_inches='tight')
display(plt.gcf())
plt.close()

print("\n" + "="*80)
print("TEMPORAL ANALYSIS: KEY FINDINGS")
print("="*80)

early_period = year_summary[year_summary['year'].between(2020, 2023)]['case_count'].mean()
recent_period = year_summary[year_summary['year'].between(2024, 2025)]['case_count'].mean()
increase_pct = ((recent_period - early_period) / early_period) * 100

print(f"\nAverage cases per year (2020-2023): {early_period:.2f}")
print(f"Average cases per year (2024-2025): {recent_period:.2f}")
print(f"\n⚠️  INCREASE: {increase_pct:.1f}%")
print(f"\n2026 is on track to be the HIGHEST year on record.")

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC 
# MAGIC # Part 2: Geographic Distribution
# MAGIC ## Regional Patterns and State Concentrations
# MAGIC 
# MAGIC This section examines where these cases occur geographically, revealing strong regional patterns and state-level concentrations.

# COMMAND ----------

# Geographic and timeline analysis
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. Cases by state
ax1 = axes[0, 0]
state_counts = detailed_cases['state'].value_counts().head(10)
ax1.barh(range(len(state_counts)), state_counts.values, color='#E63946', edgecolor='black', linewidth=1.5)
ax1.set_yticks(range(len(state_counts)))
ax1.set_yticklabels(state_counts.index, fontsize=12, fontweight='bold')
ax1.set_xlabel('Number of Cases', fontsize=14, fontweight='bold')
ax1.set_title('Cases by State (Top 10)', fontsize=16, fontweight='bold')
ax1.grid(axis='x', alpha=0.3)

for i, v in enumerate(state_counts.values):
    ax1.text(v + 0.1, i, str(v), va='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('geographic_distribution.png', dpi=300, bbox_inches='tight')
display(plt.gcf())
plt.close()

print("\n" + "="*80)
print("GEOGRAPHIC ANALYSIS: KEY FINDINGS")
print("="*80)
print(f"\nTop 3 states account for {state_counts.head(3).sum()}/{len(detailed_cases)} cases")
print(f"That's {(state_counts.head(3).sum()/len(detailed_cases)*100):.1f}% of all cases")

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC 
# MAGIC # Part 3: Investigation Response & Accountability
# MAGIC ## Oversight, Transparency, and Family Confidence
# MAGIC 
# MAGIC This critical section examines the quality and independence of investigations.

# COMMAND ----------

# INVESTIGATION RESPONSE ANALYSIS
# Create simplified binary categories
def categorize_family_dispute(value):
    value_str = str(value).lower().strip()
    if 'yes' in value_str:
        return 'YES - Family Disputes Finding'
    elif 'no' in value_str:
        return 'NO - No Dispute'
    else:
        return 'Unknown/Not Reported'

def categorize_federal_review(value):
    value_str = str(value).lower().strip()
    if 'yes' in value_str:
        return 'YES - Has External Review'
    elif 'no' in value_str:
        return 'NO - No External Review'
    else:
        return 'Unknown/Not Reported'

detailed_cases['family_dispute_simple'] = detailed_cases['family_or_attorney_disputes_official_finding'].apply(categorize_family_dispute)
detailed_cases['federal_review_simple'] = detailed_cases['federal_or_external_review'].apply(categorize_federal_review)

fig, axes = plt.subplots(1, 2, figsize=(18, 8))

# 1. Family disputes
ax1 = axes[0]
family_dispute_counts = detailed_cases['family_dispute_simple'].value_counts()
colors_dispute = ['#E63946', '#457B9D', '#A8DADC']

labels_with_counts = [f"{label}\n({count} cases)" for label, count in zip(family_dispute_counts.index, family_dispute_counts.values)]

wedges, texts, autotexts = ax1.pie(family_dispute_counts.values, 
                                     labels=labels_with_counts,
                                     autopct='%1.1f%%', 
                                     startangle=90, 
                                     colors=colors_dispute,
                                     textprops={'fontsize': 14, 'fontweight': 'bold'},
                                     explode=[0.05 if 'YES' in str(label) else 0 for label in family_dispute_counts.index])
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(18)
    autotext.set_fontweight('bold')
ax1.set_title('Do Families Dispute Official Findings?', fontsize=16, fontweight='bold', pad=20)

# 2. Federal review
ax2 = axes[1]
federal_review_counts = detailed_cases['federal_review_simple'].value_counts()
federal_review_counts = federal_review_counts.reindex(
    [label for label in ['NO - No External Review', 'YES - Has External Review', 'Unknown/Not Reported'] if label in federal_review_counts.index]
)

colors_review = ['#E63946' if 'NO' in str(label) else '#457B9D' if 'YES' in str(label) else '#A8DADC' 
                 for label in federal_review_counts.index]

bars = ax2.bar(range(len(federal_review_counts)), 
               federal_review_counts.values, 
               color=colors_review, 
               edgecolor='black', 
               linewidth=2.5, 
               width=0.5)

ax2.set_xticks(range(len(federal_review_counts)))
ax2.set_xticklabels([label.replace(' - ', '\n') for label in federal_review_counts.index], 
                     fontsize=13, fontweight='bold', ha='center')
ax2.set_ylabel('Number of Cases', fontsize=14, fontweight='bold')
ax2.set_title('Has Federal/External Review?', fontsize=16, fontweight='bold', pad=20)
ax2.grid(axis='y', alpha=0.3)

for i, v in enumerate(federal_review_counts.values):
    pct = (v / len(detailed_cases)) * 100
    ax2.text(i, v + 0.5, f"{v}\n({pct:.1f}%)", ha='center', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('investigation_oversight.png', dpi=300, bbox_inches='tight')
display(plt.gcf())
plt.close()

print("\n" + "="*80)
print("KEY FINDINGS: OVERSIGHT & ACCOUNTABILITY")
print("="*80)

family_dispute_yes = detailed_cases[detailed_cases['family_or_attorney_disputes_official_finding'].str.contains('Yes', na=False)].shape[0]
family_dispute_pct = (family_dispute_yes / len(detailed_cases)) * 100

no_federal = detailed_cases[detailed_cases['federal_or_external_review'].str.contains('No', na=False)].shape[0]
no_federal_pct = (no_federal / len(detailed_cases)) * 100

print(f"\n⚠️  FAMILY DISPUTES: {family_dispute_yes}/{len(detailed_cases)} cases ({family_dispute_pct:.1f}%)")
print(f"    → One-third of families/attorneys dispute official suicide findings")
print(f"    → Indicates significant lack of trust in investigation process")

print(f"\n🚫 NO FEDERAL REVIEW: {no_federal}/{len(detailed_cases)} cases ({no_federal_pct:.1f}%)")
print(f"    → Nearly HALF of cases receive NO external oversight")
print(f"    → Raises serious questions about investigation independence")

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC 
# MAGIC ## Summary
# MAGIC 
# MAGIC This analysis reveals concerning patterns that demand further scrutiny and improved investigation standards.