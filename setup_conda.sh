#!/bin/bash

echo "Recreating tzf_explorer_env environment"
conda activate base
conda remove -n tzf_explorer_env --all --yes
conda env create --file environment.yml --yes

echo "Switching back to tzf_explorer_env env"
conda activate tzf_explorer_env
