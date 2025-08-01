mkdir -p download

huggingface-cli download --repo-type dataset openai/gsm8k --local-dir download/data/openai/gsm8k

huggingface-cli download --repo-type dataset hendrycks/competition_math --local-dir download/data/hendrycks/competition_math
unzip download/data/hendrycks/competition_math/data/MATH.zip -d download/data/hendrycks/competition_math/data/

huggingface-cli download --repo-type dataset ChilleD/MultiArith --local-dir download/data/ChilleD/MultiArith

huggingface-cli download --repo-type dataset curt-tigges/SVAMP --local-dir download/data/curt-tigges/SVAMP

# login needed
huggingface-cli download --repo-type dataset allenai/ZebraLogicBench-private --local-dir download/data/allenai/ZebraLogicBench-private
