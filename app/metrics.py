def precision_recall_f1(tp, fp, fn):
    """
    Calculate precision and recall metrics.
    """
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2*precision*recall/(precision+recall) if (precision+recall) else 0 
    return precision, recall, f1
def main():
    precision,recall,f1 = precision_recall_f1(0, 0, 10)
    print(f"Precision: {precision}")
    print(f"Recall: {recall}")
    print(f"f1: {f1}")

if __name__ == "__main__":
    main()