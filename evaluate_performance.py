"""
Comprehensive Performance Evaluation Script for NationGuard NLP Threat Detection System
Generates all performance metrics, ROC/AUC curves, and visualizations for research paper.
"""

import sys
import os
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    accuracy_score, 
    precision_score, 
    recall_score, 
    f1_score,
    roc_curve, 
    auc, 
    confusion_matrix,
    classification_report,
    precision_recall_curve,
    average_precision_score
)
from sklearn.model_selection import cross_val_score, StratifiedKFold
import warnings
warnings.filterwarnings('ignore')

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from app.threat_model import brain

# Set style for publication-quality plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Create output directory for results
OUTPUT_DIR = "performance_metrics"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_test_data():
    """Load and prepare test data from training_data.json"""
    print("\n" + "="*80)
    print("LOADING TEST DATA")
    print("="*80)
    
    with open('training_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    texts = [item[0] for item in data]
    labels = [item[1] for item in data]
    
    # Convert labels to binary: threat=1, safe=0, suspicious=0.5
    label_map = {'threat': 1, 'safe': 0, 'suspicious': 0.5}
    binary_labels = [label_map[label] for label in labels]
    
    print(f"[OK] Loaded {len(texts)} samples")
    print(f"  - Threat samples: {labels.count('threat')}")
    print(f"  - Safe samples: {labels.count('safe')}")
    print(f"  - Suspicious samples: {labels.count('suspicious')}")
    
    return texts, binary_labels, labels


def get_model_predictions(texts):
    """Get model predictions for all texts"""
    print("\n" + "="*80)
    print("GENERATING PREDICTIONS")
    print("="*80)
    
    predictions = []
    probabilities = []
    
    for i, text in enumerate(texts):
        if (i + 1) % 100 == 0:
            print(f"  Processing {i+1}/{len(texts)}...")
        
        # Get ML probability from the brain
        prob = brain.predict_ml(text)
        probabilities.append(prob)
        
        # Threshold at 0.5 for binary classification
        pred = 1 if prob > 0.5 else 0
        predictions.append(pred)
    
    print(f"[OK] Generated {len(predictions)} predictions")
    
    return np.array(predictions), np.array(probabilities)


def calculate_basic_metrics(y_true, y_pred):
    """Calculate and display basic performance metrics"""
    print("\n" + "="*80)
    print("BASIC PERFORMANCE METRICS")
    print("="*80)
    
    # Convert to binary (0 or 1) for metric calculation
    y_true_binary = (np.array(y_true) >= 0.5).astype(int)
    
    accuracy = accuracy_score(y_true_binary, y_pred)
    precision = precision_score(y_true_binary, y_pred, zero_division=0)
    recall = recall_score(y_true_binary, y_pred, zero_division=0)
    f1 = f1_score(y_true_binary, y_pred, zero_division=0)
    
    metrics = {
        'Accuracy': accuracy,
        'Precision': precision,
        'Recall': recall,
        'F1-Score': f1
    }
    
    print("\n[METRICS] Performance Metrics:")
    print("-" * 40)
    for metric, value in metrics.items():
        print(f"  {metric:15s}: {value:.4f} ({value*100:.2f}%)")
    
    # Save metrics to file
    with open(f'{OUTPUT_DIR}/metrics.txt', 'w') as f:
        f.write("="*60 + "\n")
        f.write("NATIONGUARD NLP THREAT DETECTION SYSTEM\n")
        f.write("PERFORMANCE METRICS\n")
        f.write("="*60 + "\n\n")
        for metric, value in metrics.items():
            f.write(f"{metric:15s}: {value:.4f} ({value*100:.2f}%)\n")
    
    return metrics


def generate_classification_report(y_true, y_pred, labels):
    """Generate detailed classification report"""
    print("\n" + "="*80)
    print("CLASSIFICATION REPORT")
    print("="*80)
    
    # Convert to binary
    y_true_binary = (np.array(y_true) >= 0.5).astype(int)
    
    report = classification_report(
        y_true_binary, 
        y_pred, 
        target_names=['Safe', 'Threat'],
        zero_division=0
    )
    
    print("\n" + report)
    
    # Save report
    with open(f'{OUTPUT_DIR}/classification_report.txt', 'a') as f:
        f.write("\n\n" + "="*60 + "\n")
        f.write("DETAILED CLASSIFICATION REPORT\n")
        f.write("="*60 + "\n\n")
        f.write(report)
    
    return report


def plot_confusion_matrix(y_true, y_pred):
    """Generate and save confusion matrix visualization"""
    print("\n" + "="*80)
    print("GENERATING CONFUSION MATRIX")
    print("="*80)
    
    # Convert to binary
    y_true_binary = (np.array(y_true) >= 0.5).astype(int)
    
    cm = confusion_matrix(y_true_binary, y_pred)
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(
        cm, 
        annot=True, 
        fmt='d', 
        cmap='Blues',
        xticklabels=['Safe', 'Threat'],
        yticklabels=['Safe', 'Threat'],
        cbar_kws={'label': 'Count'},
        annot_kws={'size': 16, 'weight': 'bold'}
    )
    plt.title('Confusion Matrix\nNationGuard NLP Threat Detection', 
              fontsize=16, weight='bold', pad=20)
    plt.ylabel('True Label', fontsize=14, weight='bold')
    plt.xlabel('Predicted Label', fontsize=14, weight='bold')
    plt.tight_layout()
    
    # Save figure
    plt.savefig(f'{OUTPUT_DIR}/confusion_matrix.png', dpi=300, bbox_inches='tight')
    plt.savefig(f'{OUTPUT_DIR}/confusion_matrix.pdf', bbox_inches='tight')
    print(f"[OK] Saved confusion matrix to {OUTPUT_DIR}/confusion_matrix.png")
    plt.close()


def plot_roc_curve(y_true, y_prob):
    """Generate and save ROC curve with AUC"""
    print("\n" + "="*80)
    print("GENERATING ROC CURVE")
    print("="*80)
    
    # Convert to binary
    y_true_binary = (np.array(y_true) >= 0.5).astype(int)
    
    # Calculate ROC curve
    fpr, tpr, thresholds = roc_curve(y_true_binary, y_prob)
    roc_auc = auc(fpr, tpr)
    
    plt.figure(figsize=(10, 8))
    plt.plot(fpr, tpr, color='darkorange', lw=3, 
             label=f'ROC curve (AUC = {roc_auc:.4f})')
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', 
             label='Random Classifier')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate', fontsize=14, weight='bold')
    plt.ylabel('True Positive Rate', fontsize=14, weight='bold')
    plt.title('Receiver Operating Characteristic (ROC) Curve\nNationGuard NLP Threat Detection', 
              fontsize=16, weight='bold', pad=20)
    plt.legend(loc="lower right", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Save figure
    plt.savefig(f'{OUTPUT_DIR}/roc_curve.png', dpi=300, bbox_inches='tight')
    plt.savefig(f'{OUTPUT_DIR}/roc_curve.pdf', bbox_inches='tight')
    print(f"[OK] Saved ROC curve to {OUTPUT_DIR}/roc_curve.png")
    print(f"  AUC Score: {roc_auc:.4f} ({roc_auc*100:.2f}%)")
    plt.close()
    
    # Save AUC to metrics file
    with open(f'{OUTPUT_DIR}/metrics.txt', 'a') as f:
        f.write(f"\nAUC Score       : {roc_auc:.4f} ({roc_auc*100:.2f}%)\n")
    
    return roc_auc


def plot_precision_recall_curve(y_true, y_prob):
    """Generate and save Precision-Recall curve"""
    print("\n" + "="*80)
    print("GENERATING PRECISION-RECALL CURVE")
    print("="*80)
    
    # Convert to binary
    y_true_binary = (np.array(y_true) >= 0.5).astype(int)
    
    # Calculate Precision-Recall curve
    precision, recall, thresholds = precision_recall_curve(y_true_binary, y_prob)
    avg_precision = average_precision_score(y_true_binary, y_prob)
    
    plt.figure(figsize=(10, 8))
    plt.plot(recall, precision, color='blue', lw=3,
             label=f'PR curve (AP = {avg_precision:.4f})')
    plt.xlabel('Recall', fontsize=14, weight='bold')
    plt.ylabel('Precision', fontsize=14, weight='bold')
    plt.title('Precision-Recall Curve\nNationGuard NLP Threat Detection', 
              fontsize=16, weight='bold', pad=20)
    plt.legend(loc="lower left", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.tight_layout()
    
    # Save figure
    plt.savefig(f'{OUTPUT_DIR}/precision_recall_curve.png', dpi=300, bbox_inches='tight')
    plt.savefig(f'{OUTPUT_DIR}/precision_recall_curve.pdf', bbox_inches='tight')
    print(f"[OK] Saved Precision-Recall curve to {OUTPUT_DIR}/precision_recall_curve.png")
    print(f"  Average Precision: {avg_precision:.4f} ({avg_precision*100:.2f}%)")
    plt.close()
    
    # Save AP to metrics file
    with open(f'{OUTPUT_DIR}/metrics.txt', 'a') as f:
        f.write(f"Avg Precision   : {avg_precision:.4f} ({avg_precision*100:.2f}%)\n")
    
    return avg_precision


def plot_metrics_comparison():
    """Generate bar chart comparing all metrics"""
    print("\n" + "="*80)
    print("GENERATING METRICS COMPARISON CHART")
    print("="*80)
    
    # Read metrics from file
    metrics = {}
    with open(f'{OUTPUT_DIR}/metrics.txt', 'r') as f:
        for line in f:
            if ':' in line and not line.startswith('='):
                parts = line.split(':')
                if len(parts) == 2:
                    metric_name = parts[0].strip()
                    value_str = parts[1].strip().split(' ')[0]
                    try:
                        metrics[metric_name] = float(value_str)
                    except:
                        pass
    
    if not metrics:
        print("[WARNING] No metrics found to plot")
        return
    
    # Create bar chart
    fig, ax = plt.subplots(figsize=(12, 6))
    metric_names = list(metrics.keys())
    metric_values = list(metrics.values())
    
    bars = ax.bar(metric_names, metric_values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F'])
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.3f}\n({height*100:.1f}%)',
                ha='center', va='bottom', fontsize=10, weight='bold')
    
    ax.set_ylabel('Score', fontsize=14, weight='bold')
    ax.set_title('Performance Metrics Comparison\nNationGuard NLP Threat Detection', 
                 fontsize=16, weight='bold', pad=20)
    ax.set_ylim([0, 1.1])
    ax.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    # Save figure
    plt.savefig(f'{OUTPUT_DIR}/metrics_comparison.png', dpi=300, bbox_inches='tight')
    plt.savefig(f'{OUTPUT_DIR}/metrics_comparison.pdf', bbox_inches='tight')
    print(f"[OK] Saved metrics comparison to {OUTPUT_DIR}/metrics_comparison.png")
    plt.close()


def plot_class_distribution(labels):
    """Plot distribution of classes in dataset"""
    print("\n" + "="*80)
    print("GENERATING CLASS DISTRIBUTION CHART")
    print("="*80)
    
    from collections import Counter
    label_counts = Counter(labels)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Bar chart
    colors = ['#4CAF50', '#FFC107', '#F44336']
    bars = ax1.bar(label_counts.keys(), label_counts.values(), color=colors)
    ax1.set_ylabel('Count', fontsize=12, weight='bold')
    ax1.set_title('Class Distribution (Bar Chart)', fontsize=14, weight='bold')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=11, weight='bold')
    
    # Pie chart
    ax2.pie(label_counts.values(), labels=label_counts.keys(), autopct='%1.1f%%',
            colors=colors, startangle=90, textprops={'fontsize': 12, 'weight': 'bold'})
    ax2.set_title('Class Distribution (Pie Chart)', fontsize=14, weight='bold')
    
    plt.suptitle('Dataset Class Distribution\nNationGuard NLP Training Data', 
                 fontsize=16, weight='bold', y=1.02)
    plt.tight_layout()
    
    # Save figure
    plt.savefig(f'{OUTPUT_DIR}/class_distribution.png', dpi=300, bbox_inches='tight')
    plt.savefig(f'{OUTPUT_DIR}/class_distribution.pdf', bbox_inches='tight')
    print(f"[OK] Saved class distribution to {OUTPUT_DIR}/class_distribution.png")
    plt.close()


def plot_threshold_analysis(y_true, y_prob):
    """Analyze performance at different thresholds"""
    print("\n" + "="*80)
    print("GENERATING THRESHOLD ANALYSIS")
    print("="*80)
    
    y_true_binary = (np.array(y_true) >= 0.5).astype(int)
    
    thresholds = np.arange(0.0, 1.01, 0.05)
    accuracies = []
    precisions = []
    recalls = []
    f1_scores = []
    
    for threshold in thresholds:
        y_pred_threshold = (y_prob >= threshold).astype(int)
        
        accuracies.append(accuracy_score(y_true_binary, y_pred_threshold))
        precisions.append(precision_score(y_true_binary, y_pred_threshold, zero_division=0))
        recalls.append(recall_score(y_true_binary, y_pred_threshold, zero_division=0))
        f1_scores.append(f1_score(y_true_binary, y_pred_threshold, zero_division=0))
    
    plt.figure(figsize=(12, 8))
    plt.plot(thresholds, accuracies, 'o-', label='Accuracy', linewidth=2, markersize=6)
    plt.plot(thresholds, precisions, 's-', label='Precision', linewidth=2, markersize=6)
    plt.plot(thresholds, recalls, '^-', label='Recall', linewidth=2, markersize=6)
    plt.plot(thresholds, f1_scores, 'd-', label='F1-Score', linewidth=2, markersize=6)
    
    plt.xlabel('Classification Threshold', fontsize=14, weight='bold')
    plt.ylabel('Score', fontsize=14, weight='bold')
    plt.title('Performance Metrics vs Classification Threshold\nNationGuard NLP Threat Detection', 
              fontsize=16, weight='bold', pad=20)
    plt.legend(loc='best', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.tight_layout()
    
    # Save figure
    plt.savefig(f'{OUTPUT_DIR}/threshold_analysis.png', dpi=300, bbox_inches='tight')
    plt.savefig(f'{OUTPUT_DIR}/threshold_analysis.pdf', bbox_inches='tight')
    print(f"[OK] Saved threshold analysis to {OUTPUT_DIR}/threshold_analysis.png")
    plt.close()


def generate_summary_report():
    """Generate a comprehensive summary report"""
    print("\n" + "="*80)
    print("GENERATING SUMMARY REPORT")
    print("="*80)
    
    summary = f"""
{'='*80}
NATIONGUARD NLP THREAT DETECTION SYSTEM
COMPREHENSIVE PERFORMANCE EVALUATION REPORT
{'='*80}

GENERATED OUTPUTS:
------------------
1. metrics.txt                     - Complete performance metrics
2. classification_report.txt       - Detailed classification report
3. confusion_matrix.png/pdf        - Confusion matrix heatmap
4. roc_curve.png/pdf              - ROC curve with AUC score
5. precision_recall_curve.png/pdf  - Precision-Recall curve
6. metrics_comparison.png/pdf      - Bar chart of all metrics
7. class_distribution.png/pdf      - Dataset class distribution
8. threshold_analysis.png/pdf      - Performance vs threshold analysis

All files are saved in the '{OUTPUT_DIR}' directory.

USAGE FOR RESEARCH PAPER:
-------------------------
- Include confusion_matrix.png for classification visualization
- Include roc_curve.png for model discrimination capability
- Include precision_recall_curve.png for imbalanced dataset analysis
- Include metrics_comparison.png for overall performance overview
- Copy metrics from metrics.txt for results table
- Use classification_report.txt for detailed per-class analysis

{'='*80}
EVALUATION COMPLETE!
{'='*80}
"""
    
    print(summary)
    
    with open(f'{OUTPUT_DIR}/SUMMARY.txt', 'w') as f:
        f.write(summary)
    
    print(f"\n[SUCCESS] All performance metrics and visualizations generated successfully!")
    print(f"[INFO] Results saved in: {OUTPUT_DIR}/")


def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("NATIONGUARD NLP THREAT DETECTION SYSTEM")
    print("COMPREHENSIVE PERFORMANCE EVALUATION")
    print("="*80)
    
    # Load data
    texts, binary_labels, original_labels = load_test_data()
    
    # Get predictions
    predictions, probabilities = get_model_predictions(texts)
    
    # Calculate metrics
    metrics = calculate_basic_metrics(binary_labels, predictions)
    
    # Generate classification report
    generate_classification_report(binary_labels, predictions, original_labels)
    
    # Generate all visualizations
    plot_confusion_matrix(binary_labels, predictions)
    plot_roc_curve(binary_labels, probabilities)
    plot_precision_recall_curve(binary_labels, probabilities)
    plot_metrics_comparison()
    plot_class_distribution(original_labels)
    plot_threshold_analysis(binary_labels, probabilities)
    
    # Generate summary report
    generate_summary_report()


if __name__ == "__main__":
    main()
