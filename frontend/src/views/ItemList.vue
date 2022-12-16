<script>
export default {
  name: 'ItemList',
  props: {
    filter: {
      type: [String],
      required: true,
    },
  },
  data() {
    return {
      columns: [
        {
          label: '도서관명',
          field: 'item_name',
          link: 'item_link',
        },
        {
          label: '제목',
          field: 'title',
          link: 'link',
        },
        {
          label: '시작일 ~ 종료일',
          field: (row) =>
            `${new Date(row.course_start_date).toLocaleString('ko', {
              hour12: false,
              dateStyle: 'short',
              timeStyle: 'short',
            })} ~ ${new Date(row.course_end_date).toLocaleString('ko', {
              hour12: false,
              dateStyle: 'short',
              timeStyle: 'short',
            })}`,
        },
        {
          label: '모집대상',
          field: 'target',
        },
        // {
        //   label: '모집인원',
        //   field: 'total_number',
        // },
        // {
        //   label: '현재인원',
        //   field: 'current_total_number',
        // },
        {
          label: '상태',
          field: 'status',
        },
      ],
      // filter: '',
      items: [],
      page: 1,
      page_per_count: 5,
      total_count: 0,
    };
  },
  async created() {
    const data = await this.axios
      .get(`/api/items/?page=${this.page}`)
      .then((response) => {
        return response.data;
      });
    this.items = data.items;
    this.total_count = data.count;
    // const el = this.$refs.filterRef.getNativeElement();
    // el.addEventListener('input', (e) => {
    //   this.filter = e.target.value;
    // });
    // #FIXME: Integrate Searchbar app and this view.
    // const mainfilter_el = this.$refs.mainfilterRef.getNativeElement();
    // console.log(mainfilter_el);
    // mainfilter_el.addEventListener('input', (e) => {
    //   console.log(e.target.value);
    // });
  },
  methods: {
    onLoad(index, done) {
      if (this.total_count / this.page_per_count <= this.page) {
        done();
      }
      setTimeout(async () => {
        if (this.total_count / this.page_per_count > this.page) {
          this.page += 1;
          const data = await this.axios
            .get(`/api/items/?page=${this.page}`)
            .then((response) => {
              return response.data;
            });
          this.items.push(...data.items);
          done();
        }
      }, 500);
    },
  },
};
</script>
<template>
  <div>
    <q-infinite-scroll :offset="250" @load="onLoad">
      <q-table
        :rows-per-page-options="[0]"
        grid
        :rows="items"
        :columns="columns"
        row-key="id"
        :filter="filter"
      >
        <template #item="props">
          <div class="q-table__grid-item col-xs-12 col-sm-6 col-md-4 col-lg-3">
            <div class="q-table__grid-item-card q-table__card">
              <div
                v-for="(col, index) in props.cols"
                :key="col.field"
                class="q-table__grid-item-row"
              >
                <div class="q-table__grid-item-title row justify-between">
                  <div>
                    {{ col.label }}
                  </div>
                  <div v-if="index == 0">
                    업데이트:
                    {{
                      new Date(props.row.updated_at).toLocaleString('ko', {
                        hour12: false,
                        dateStyle: 'short',
                      })
                    }}
                  </div>
                </div>
                <div
                  v-if="col.field == 'status'"
                  :class="`q-table__grid-item-value ${
                    col.value != '접수마감' ? 'text-red-5' : ''
                  }`"
                >
                  {{ col.value }}
                </div>
                <template v-else-if="col.link">
                  <div class="q-table__grid-item-value">
                    <a :href="props.row[col.link]" target="_blank">{{
                      col.value
                    }}</a>
                  </div>
                </template>
                <div v-else class="q-table__grid-item-value">
                  {{ col.value }}
                </div>
              </div>
            </div>
          </div>
        </template>
      </q-table>
      <template #loading>
        <div class="row justify-center q-my-md">
          <q-spinner-dots color="primary" size="40px"></q-spinner-dots>
        </div>
      </template>
    </q-infinite-scroll>
  </div>
</template>
