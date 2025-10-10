import kagglehub
from kagglehub.datasets import KaggleDatasetAdapter
import warnings

# Suppress the specific warning about the deprecated function
warnings.filterwarnings("ignore", category=UserWarning, message="Use dataset_load() instead of load_dataset().")

# Path to the specific file within the dataset
file_path = "US_Accidents_sampled.csv"

# Load the dataset
df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "sobhanmoosavi/us-accidents",
  file_path,
)

print("Tải thành công! 5 dòng đầu tiên của dữ liệu:")
print(df.head())
