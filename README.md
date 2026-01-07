CC-MPGA: A Chance and Control-based Multi-population Genetic Algorithm

This repository contains the official implementation of the paper: "A Chance and Control-based Multi-population Genetic Algorithm for Solving Large-scale Multiple Sequence Alignment Problem".



📖 Overview

Multiple Sequence Alignment (MSA) is a fundamental challenge in bioinformatics. As the number and length of sequences increase, traditional Evolutionary Computation (EC) methods often struggle to maintain high accuracy within a reasonable timeframe. Therefore, we introduce a novel method named as CC-MPGA.



✨ Key Contributions

Innovative Evolutionary Framework: A multi-population GA specifically designed to handle the complexity and multi-objective nature of MSA.

Bio-inspired Operators: Custom crossover and mutation operators that align with the biological characteristics of sequences, boosting both search efficiency and accuracy.

Large-scale Performance: Demonstrated superior performance on BAliBASE 3.0 and the massive ExtHomfam dataset (containing up to 25,000+ sequences).



🚀 Getting Started

Prerequisites

Python 3.8+

numpy

Biopython

External aligner for initialization (e.g., Kalign3)



🚀 Installation

Bash git clone https://github.com/yourusername/CC-MPGA.git

cd CC-MPGA



Usage

To run CC-MPGA on a FASTA file:

If you are a Linux user, you can run the code.

If you are a Windows user, you can run the code or use the exe file in the dist folder.



📝 Citation

If you find this code or paper useful in your research, please cite:

@article{hong2025ccmpga,
title={A Chance and Control-based Multi-population Genetic Algorithm for Solving Large-scale Multiple Sequence Alignment Problem},
author={Hong, Jun and Zhong, Jinghui and Zhan, Zhi-Hui and Zhang, Jun},
journal={IEEE Transactions on Computational Biology and Bioinformatics},
year={2025},
note={Under Review / In Press}
}

