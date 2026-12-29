// Run with node test_dashboard.js. Test rendering logic with a small DOM stub.
const fs = require('node:fs')
const vm = require('node:vm')
const source = fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
vm.runInNewContext(source + fs.readFileSync('dashboard_checks.js','utf8'), {
  document: {documentElement:{}, getElementById(id){
    return this[id] ||= {selectedIndex:id==='range'?1:0,scrollIntoView(){}}
  }}
})
