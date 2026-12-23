# dev  (fmea=fmea_prusa, dev=9, held=32, parts=31, modes=69, symptoms=144)
## Prior weighting (reliable answers, no error)
prior=m5: right first after 0..3 checks = [3, 6, 6, 7] / 9
prior=rank: right first after 0..3 checks = [5, 7, 7, 8] / 9
prior=mix: right first after 0..3 checks = [5, 6, 6, 8] / 9
chosen prior = rank
## History strength (leave-one-out on dev)
beta=0.0: dev first 8/9
beta=0.25: dev first 8/9
beta=0.5: dev first 8/9
beta=1.0: dev first 8/9
chosen beta = 0.0
